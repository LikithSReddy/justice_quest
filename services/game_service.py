import json
from datetime import datetime, date
from database import (
    db, PlayerProfile, PlayerProgress, Mission, MissionProgress,
    PlayerDecision, Achievement, PlayerAchievement, LearningHistory
)
from game_data import (
    LEVELS, ACHIEVEMENTS, MAP_LOCATIONS, MISSIONS,
    SIMULATOR_SCENARIOS, DAILY_CHALLENGES
)


def seed_game_catalog():
    """Idempotently seed Mission and Achievement tables."""
    for m_id, m in MISSIONS.items():
        if not Mission.query.get(m_id):
            db.session.add(Mission(
                id=m_id,
                order_index=m["order_index"],
                title=m["title"],
                location_id=m["location_id"],
                location_name=m["location_name"],
                difficulty=m["difficulty"],
                xp_reward=m["xp_reward"],
                summary=m["summary"],
                is_active=True
            ))
    for a in ACHIEVEMENTS:
        if not Achievement.query.get(a["id"]):
            db.session.add(Achievement(
                id=a["id"],
                name=a["name"],
                description=a["description"],
                icon=a["icon"],
                xp_bonus=a["xp_bonus"],
                criteria_type=a["criteria_type"]
            ))
    db.session.commit()


def compute_level(xp):
    current = LEVELS[0]
    next_lvl = None
    for idx, lvl in enumerate(LEVELS):
        if xp >= lvl["min_xp"]:
            current = lvl
            next_lvl = LEVELS[idx + 1] if idx + 1 < len(LEVELS) else None
    if next_lvl:
        span = next_lvl["min_xp"] - current["min_xp"]
        pct = min(100, int(((xp - current["min_xp"]) / span) * 100)) if span > 0 else 100
        next_xp = next_lvl["min_xp"]
    else:
        pct = 100
        next_xp = current["min_xp"]
    return {
        "level": current["level"],
        "title": current["title"],
        "desc": current["desc"],
        "next_level_xp": next_xp,
        "level_progress_pct": pct
    }


def ensure_player_records(user):
    profile = PlayerProfile.query.filter_by(user_id=user.id).first()
    if not profile:
        default_name = user.email.split("@")[0].capitalize() if user.email else "Citizen"
        profile = PlayerProfile(user_id=user.id, display_name=default_name)
        db.session.add(profile)

    progress = PlayerProgress.query.filter_by(user_id=user.id).first()
    if not progress:
        progress = PlayerProgress(user_id=user.id)
        db.session.add(progress)

    db.session.flush()

    for m_id in MISSIONS:
        mp = MissionProgress.query.filter_by(user_id=user.id, mission_id=m_id).first()
        if not mp:
            mp = MissionProgress(
                user_id=user.id,
                mission_id=m_id,
                status="available",
                current_node=MISSIONS[m_id]["start_node"]
            )
            db.session.add(mp)

    db.session.commit()
    return profile, progress


def _unlock_achievement(user_id, ach_id, profile):
    existing = PlayerAchievement.query.filter_by(user_id=user_id, achievement_id=ach_id).first()
    if existing:
        return None
    ach = Achievement.query.get(ach_id)
    if not ach:
        return None
    db.session.add(PlayerAchievement(user_id=user_id, achievement_id=ach_id))
    profile.xp += ach.xp_bonus
    lvl_info = compute_level(profile.xp)
    profile.level = lvl_info["level"]
    profile.level_title = lvl_info["title"]
    return {"id": ach.id, "name": ach.name, "icon": ach.icon, "xp_bonus": ach.xp_bonus}


def evaluate_achievements(user_id):
    profile = PlayerProfile.query.filter_by(user_id=user_id).first()
    progress = PlayerProgress.query.filter_by(user_id=user_id).first()
    if not profile or not progress:
        return []

    completed_ids = {
        mp.mission_id for mp in MissionProgress.query.filter_by(user_id=user_id, status="completed").all()
    }
    sim_or_learn_count = LearningHistory.query.filter_by(user_id=user_id).count()
    sim_count = LearningHistory.query.filter_by(user_id=user_id, source="simulator").count()

    newly_unlocked = []
    checks = [
        ("rights_defender", len(completed_ids) >= 1),
        ("evidence_detective", progress.evidence_discovered_count >= 5),
        ("procedure_pro", "m3_legal_notice" in completed_ids),
        ("consumer_guardian", "m2_fake_seller" in completed_ids),
        ("cyber_safety_expert", "m4_stolen_identity" in completed_ids),
        ("constitutional_explorer", "m8_know_your_rights" in completed_ids),
        ("justice_champion", len(completed_ids) >= len(MISSIONS)),
        ("knowledge_seeker", sim_count >= 1 or sim_or_learn_count >= 3),
    ]
    for ach_id, cond in checks:
        if cond:
            unlocked = _unlock_achievement(user_id, ach_id, profile)
            if unlocked:
                newly_unlocked.append(unlocked)
    if newly_unlocked:
        db.session.commit()
    return newly_unlocked


def award_xp(user_id, amount, source, topic, summary=""):
    profile = PlayerProfile.query.filter_by(user_id=user_id).first()
    if not profile:
        return 0, []
    profile.xp += max(0, int(amount))
    lvl_info = compute_level(profile.xp)
    profile.level = lvl_info["level"]
    profile.level_title = lvl_info["title"]
    db.session.add(LearningHistory(
        user_id=user_id,
        source=source,
        topic=topic,
        summary=summary,
        xp_awarded=max(0, int(amount))
    ))
    db.session.commit()
    newly_unlocked = evaluate_achievements(user_id)
    return profile.xp, newly_unlocked


def get_daily_challenge_for_user(progress):
    today_str = date.today().isoformat()
    idx = date.today().toordinal() % len(DAILY_CHALLENGES)
    ch = DAILY_CHALLENGES[idx]
    completed_today = (progress.daily_challenge_last_date == today_str)
    return {
        "id": ch["id"],
        "question": ch["question"],
        "options": [{"id": o["id"], "text": o["text"]} for o in ch["options"]],
        "xp": ch["xp"],
        "completed_today": completed_today,
        "streak": progress.daily_challenge_streak
    }


def get_dashboard_state(user):
    profile, progress = ensure_player_records(user)
    lvl_info = compute_level(profile.xp)

    mps = {
        mp.mission_id: mp
        for mp in MissionProgress.query.filter_by(user_id=user.id).all()
    }

    missions_list = []
    completed_count = 0
    continue_mission_id = None
    for m_id, m in sorted(MISSIONS.items(), key=lambda x: x[1]["order_index"]):
        mp = mps.get(m_id)
        status = mp.status if mp else "available"
        if status == "completed":
            completed_count += 1
        elif status == "in_progress" and not continue_mission_id:
            continue_mission_id = m_id
        missions_list.append({
            "id": m_id,
            "order_index": m["order_index"],
            "title": m["title"],
            "location_id": m["location_id"],
            "location_name": m["location_name"],
            "difficulty": m["difficulty"],
            "xp_reward": m["xp_reward"],
            "summary": m["summary"],
            "legal_concepts": m["legal_concepts"],
            "status": status,
            "trust_score": mp.trust_score if mp else 50,
            "xp_earned": mp.xp_earned if mp else 0
        })

    if not continue_mission_id:
        for m_item in missions_list:
            if m_item["status"] != "completed":
                continue_mission_id = m_item["id"]
                break

    unlocked_map = {
        pa.achievement_id: pa.unlocked_at.strftime("%Y-%m-%d")
        for pa in PlayerAchievement.query.filter_by(user_id=user.id).all()
    }
    achievements_list = []
    for a in ACHIEVEMENTS:
        achievements_list.append({
            **a,
            "unlocked": a["id"] in unlocked_map,
            "unlocked_at": unlocked_map.get(a["id"])
        })

    concepts = json.loads(progress.concepts_learned or "[]")
    resources = json.loads(progress.resources_discovered or "[]")
    history = LearningHistory.query.filter_by(user_id=user.id).order_by(LearningHistory.created_at.desc()).limit(10).all()

    total_missions = len(MISSIONS)
    completion_pct = int((completed_count / total_missions) * 100) if total_missions else 0

    return {
        "profile": {
            "display_name": profile.display_name,
            "avatar": profile.avatar,
            "xp": profile.xp,
            **lvl_info
        },
        "progress": {
            "missions_completed": completed_count,
            "total_missions": total_missions,
            "completion_pct": completion_pct,
            "evidence_discovered_count": progress.evidence_discovered_count,
            "documents_understood_count": progress.documents_understood_count,
            "concepts_learned": concepts,
            "resources_discovered": resources,
            "roadmaps_explored": progress.roadmaps_explored
        },
        "continue_mission_id": continue_mission_id,
        "missions": missions_list,
        "map_locations": MAP_LOCATIONS,
        "achievements": achievements_list,
        "daily_challenge": get_daily_challenge_for_user(progress),
        "learning_history": [
            {
                "source": h.source,
                "topic": h.topic,
                "summary": h.summary,
                "xp_awarded": h.xp_awarded,
                "created_at": h.created_at.strftime("%Y-%m-%d %H:%M")
            } for h in history
        ]
    }


def start_or_resume_mission(user, mission_id, restart=False):
    if mission_id not in MISSIONS:
        return None
    ensure_player_records(user)
    m = MISSIONS[mission_id]
    mp = MissionProgress.query.filter_by(user_id=user.id, mission_id=mission_id).first()

    if restart or mp.status == "available":
        mp.status = "in_progress"
        mp.current_node = m["start_node"]
        mp.trust_score = 50
        mp.started_at = datetime.utcnow()
        if restart:
            mp.discovered_evidence = "[]"
        db.session.commit()

    node_id = mp.current_node or m["start_node"]
    if node_id not in m["nodes"]:
        node_id = m["start_node"]
    node = m["nodes"][node_id]

    discovered = json.loads(mp.discovered_evidence or "[]")
    return {
        "mission": {
            "id": m["id"],
            "title": m["title"],
            "location_name": m["location_name"],
            "difficulty": m["difficulty"],
            "summary": m["summary"],
            "characters": m["characters"],
            "legal_concepts": m["legal_concepts"],
            "evidence": m["evidence"]
        },
        "state": {
            "status": mp.status,
            "current_node": node_id,
            "trust_score": mp.trust_score,
            "discovered_evidence": discovered,
            "xp_earned": mp.xp_earned
        },
        "node": {
            "id": node_id,
            **node
        }
    }


def discover_clue(user_id, mission_id, clue_id):
    if mission_id not in MISSIONS:
        return {"status": "error", "message": "Mission not found"}, 404
    m = MISSIONS[mission_id]
    target_clue = None
    for ev in m["evidence"]:
        for cl in ev["key_clues"]:
            if cl["id"] == clue_id:
                target_clue = cl
                break
    if not target_clue:
        return {"status": "error", "message": "Clue not found"}, 404

    mp = MissionProgress.query.filter_by(user_id=user_id, mission_id=mission_id).first()
    progress = PlayerProgress.query.filter_by(user_id=user_id).first()
    discovered = json.loads(mp.discovered_evidence or "[]")

    xp_gained = 0
    newly_unlocked = []
    if clue_id not in discovered:
        discovered.append(clue_id)
        mp.discovered_evidence = json.dumps(discovered)
        mp.xp_earned += target_clue["xp"]
        progress.evidence_discovered_count += 1
        db.session.commit()
        xp_gained = target_clue["xp"]
        _, newly_unlocked = award_xp(
            user_id, xp_gained, "mission",
            f"Evidence: {target_clue['label']}",
            target_clue["explanation"]
        )

    return {
        "status": "success",
        "clue": target_clue,
        "discovered_evidence": discovered,
        "xp_gained": xp_gained,
        "newly_unlocked": newly_unlocked
    }, 200


def submit_decision(user_id, mission_id, choice_id):
    if mission_id not in MISSIONS:
        return {"status": "error", "message": "Mission not found"}, 404
    m = MISSIONS[mission_id]
    mp = MissionProgress.query.filter_by(user_id=user_id, mission_id=mission_id).first()
    progress = PlayerProgress.query.filter_by(user_id=user_id).first()
    profile = PlayerProfile.query.filter_by(user_id=user_id).first()

    curr_node_id = mp.current_node or m["start_node"]
    curr_node = m["nodes"].get(curr_node_id)
    if not curr_node or curr_node.get("is_terminal"):
        return {"status": "error", "message": "Mission node has no active choices"}, 400

    chosen = None
    for ch in curr_node.get("choices", []):
        if ch["id"] == choice_id:
            chosen = ch
            break
    if not chosen:
        return {"status": "error", "message": "Invalid choice"}, 400

    next_node_id = chosen["next_node"]
    next_node = m["nodes"][next_node_id]

    mp.trust_score = max(0, min(100, mp.trust_score + chosen.get("trust_delta", 0)))
    mp.current_node = next_node_id
    step_xp = chosen.get("xp", 15)
    was_completed = (mp.status == "completed")

    total_xp_gained = 0
    if not was_completed:
        total_xp_gained += step_xp
        mp.xp_earned += step_xp

    db.session.add(PlayerDecision(
        user_id=user_id,
        mission_id=mission_id,
        node_id=curr_node_id,
        choice_id=choice_id,
        choice_text=chosen["text"],
        consequence_summary=next_node.get("dialogue", "")[:250],
        xp_awarded=step_xp if not was_completed else 0
    ))

    if next_node.get("is_terminal"):
        mp.status = "completed"
        mp.completed_at = datetime.utcnow()
        if not was_completed:
            bonus = next_node.get("xp_bonus", m["xp_reward"] // 2)
            total_xp_gained += bonus
            mp.xp_earned += bonus
            progress.missions_completed += 1
            concepts = json.loads(progress.concepts_learned or "[]")
            for c in m["legal_concepts"]:
                if c not in concepts:
                    concepts.append(c)
            progress.concepts_learned = json.dumps(concepts)

    db.session.commit()

    newly_unlocked = []
    if total_xp_gained > 0:
        _, newly_unlocked = award_xp(
            user_id, total_xp_gained, "mission",
            m["title"],
            next_node.get("learning_summary", chosen["text"])
        )
    else:
        newly_unlocked = evaluate_achievements(user_id)

    db.session.refresh(profile)
    lvl_info = compute_level(profile.xp)

    return {
        "status": "success",
        "trust_score": mp.trust_score,
        "xp_gained": total_xp_gained,
        "total_xp": profile.xp,
        "level_info": lvl_info,
        "newly_unlocked": newly_unlocked,
        "node": {
            "id": next_node_id,
            **next_node
        },
        "mission_status": mp.status
    }, 200


def evaluate_simulator_response(user_id, scenario_id, user_answer, rag_service, llm_service):
    scenario = next((s for s in SIMULATOR_SCENARIOS if s["id"] == scenario_id), None)
    if not scenario:
        return {"status": "error", "message": "Scenario not found"}, 404

    answer_lower = (user_answer or "").lower()
    if len(answer_lower.strip()) < 10:
        return {"status": "error", "message": "Please provide a more detailed analysis (at least 10 characters)."}, 400

    matched = []
    gaps = []
    for item in scenario["rubric"]:
        hit = any(kw in answer_lower for kw in item["keywords"])
        if hit:
            matched.append({"concept": item["concept"], "feedback": item["feedback"]})
        else:
            gaps.append({"concept": item["concept"], "feedback": item["feedback"]})

    total = len(scenario["rubric"])
    score_pct = int((len(matched) / total) * 100) if total else 0
    xp_award = 25 + int((score_pct / 100) * 50)

    legal_context = rag_service.search_legal_context(scenario["rag_query"], k=3)

    ai_reasoning = ""
    try:
        sys_prompt = (
            "You are the NyayaSetu Adaptive AI Case Simulator Evaluator. "
            "Given a fictional legal scenario, expert rubric results (matched concepts & knowledge gaps), "
            "and retrieved legal context, write a crisp 3-4 bullet educational explanation of why the expert criteria matter. "
            "Do NOT invent case law or give binding legal advice. Include a brief educational disclaimer."
        )
        usr_prompt = (
            f"SCENARIO: {scenario['situation']}\n"
            f"PLAYER ANSWER: {user_answer}\n"
            f"MATCHED CONCEPTS: {[m['concept'] for m in matched]}\n"
            f"KNOWLEDGE GAPS: {[g['concept'] for g in gaps]}\n"
            f"RAG CONTEXT:\n{legal_context[:1500]}"
        )
        comp = llm_service.get_completion(
            [{"role": "system", "content": sys_prompt}, {"role": "user", "content": usr_prompt}],
            stream=False, max_tokens=500
        )
        ai_reasoning = comp.choices[0].message.content
    except Exception:
        ai_reasoning = (
            "• Focus on preserving primary evidence (records, timestamps, receipts) before escalating.\n\n"
            "• Use official, documented channels (written notices, helplines 1930/1915, or Legal Services Authorities).\n\n"
            "• Educational simulation only — consult a qualified advocate or NALSA for real cases."
        )

    rec_mission = MISSIONS.get(scenario["recommended_mission_id"])
    total_xp, newly_unlocked = award_xp(
        user_id, xp_award, "simulator",
        f"AI Simulator: {scenario['title']}",
        f"Score {score_pct}% | Gaps: {', '.join(g['concept'] for g in gaps) or 'None'}"
    )

    return {
        "status": "success",
        "score_pct": score_pct,
        "matched": matched,
        "gaps": gaps,
        "ai_reasoning": ai_reasoning,
        "rag_snippet": legal_context[:500],
        "xp_gained": xp_award,
        "total_xp": total_xp,
        "newly_unlocked": newly_unlocked,
        "recommended_mission": {
            "id": rec_mission["id"],
            "title": rec_mission["title"],
            "location_name": rec_mission["location_name"]
        } if rec_mission else None
    }, 200
