/**
 * NYAYASETU: JUSTICE QUEST — quest.js
 * Interactive Game Dashboard, Branching Engine, Evidence Board, Map, Simulator & Beyond the Game
 */

let questState = null;
let activeMission = null;
let activeMissionState = null;
let activeSimScenarioId = null;

const AVATAR_ICONS = {
    citizen: "🧑",
    investigator: "🕵️",
    advocate: "⚖️",
    scholar: "🎓"
};

function toggleProfileEdit() {
    const box = document.getElementById('profile-edit-box');
    box.classList.toggle('hidden');
    if (!box.classList.contains('hidden') && questState) {
        document.getElementById('edit-name-inp').value = questState.profile.display_name || '';
        document.getElementById('edit-avatar-sel').value = questState.profile.avatar || 'citizen';
    }
}

async function savePlayerProfile() {
    const display_name = document.getElementById('edit-name-inp').value.trim();
    const avatar = document.getElementById('edit-avatar-sel').value;
    const res = await fetch('/api/game/profile', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ display_name, avatar })
    });
    const json = await res.json();
    if (json.status === 'success') {
        document.getElementById('profile-edit-box').classList.add('hidden');
        showQuestToast('✅ Profile updated!');
        loadQuestDashboard();
    }
}

function showQuestToast(msg) {
    const t = document.createElement('div');
    t.className = 'toast-banner';
    t.innerHTML = msg;
    document.body.appendChild(t);
    setTimeout(() => t.remove(), 3800);
}

function switchAppMode(mode) {
    const questShell = document.getElementById('quest-shell');
    const homeView = document.getElementById('home-view');
    const dashView = document.getElementById('dashboard-view');

    document.querySelectorAll('.mode-pill').forEach(p => p.classList.remove('active'));
    const activePill = document.getElementById(`pill-${mode}`);
    if (activePill) activePill.classList.add('active');

    if (mode === 'quest') {
        if (!AUTHENTICATED) {
            window.location.href = '/login';
            return;
        }
        homeView.classList.add('hidden');
        dashView.classList.add('hidden');
        questShell.classList.remove('hidden');
        loadQuestDashboard();
    } else if (mode === 'realworld') {
        if (!AUTHENTICATED) {
            window.location.href = '/login';
            return;
        }
        questShell.classList.add('hidden');
        homeView.classList.add('hidden');
        dashView.classList.remove('hidden');
    } else {
        questShell.classList.add('hidden');
        dashView.classList.add('hidden');
        homeView.classList.remove('hidden');
    }
}

function showQuestTab(tabId) {
    ['tab-command', 'tab-map', 'tab-simulator', 'tab-beyond', 'mission-playroom'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.classList.add('hidden');
    });
    document.querySelectorAll('.jq-nav-btn').forEach(b => b.classList.remove('active'));
    const navBtn = document.getElementById(`nav-${tabId}`);
    if (navBtn) navBtn.classList.add('active');

    const target = document.getElementById(tabId);
    if (target) target.classList.remove('hidden');

    if (tabId === 'tab-simulator') loadSimulatorScenarios();
    if (tabId === 'tab-beyond') loadBeyondTheGame();
}

async function loadQuestDashboard() {
    try {
        const res = await fetch('/api/game/dashboard');
        const json = await res.json();
        if (json.status !== 'success') return;
        questState = json.data;
        renderCommandDeck();
        renderWorldMap();
    } catch (e) {
        console.error('Failed to load dashboard:', e);
    }
}

function renderCommandDeck() {
    const { profile, progress, missions, achievements, daily_challenge, learning_history, continue_mission_id } = questState;

    document.getElementById('jq-avatar').innerText = AVATAR_ICONS[profile.avatar] || "🧑";
    document.getElementById('jq-player-name').innerText = profile.display_name;
    document.getElementById('jq-lvl-badge').innerText = `LEVEL ${profile.level} — ${profile.title}`;
    document.getElementById('jq-lvl-desc').innerText = profile.desc;
    document.getElementById('jq-xp-text').innerText = `${profile.xp} XP (Next Level: ${profile.next_level_xp} XP)`;
    document.getElementById('jq-xp-fill').style.width = `${profile.level_progress_pct}%`;

    document.getElementById('stat-missions').innerText = `${progress.missions_completed}/${progress.total_missions}`;
    document.getElementById('stat-pct').innerText = `${progress.completion_pct}%`;
    document.getElementById('stat-evidence').innerText = progress.evidence_discovered_count;
    document.getElementById('stat-docs').innerText = progress.documents_understood_count;

    const contBtn = document.getElementById('btn-continue-journey');
    if (continue_mission_id) {
        const m = missions.find(x => x.id === continue_mission_id);
        contBtn.innerText = `▶ Continue: ${m ? m.title : 'Next Mission'}`;
        contBtn.onclick = () => openMission(continue_mission_id);
    } else {
        contBtn.innerText = "🏆 All Missions Completed!";
        contBtn.onclick = () => showQuestTab('tab-simulator');
    }

    // Daily Challenge
    const dcBox = document.getElementById('daily-challenge-box');
    if (daily_challenge.completed_today) {
        dcBox.innerHTML = `
            <div style="font-size:12px; color:var(--jq-emerald); font-weight:700;">✅ Completed Today! (Streak: ${daily_challenge.streak} 🔥)</div>
            <p style="font-size:12.5px; color:var(--jq-muted); margin-top:6px;">${daily_challenge.question}</p>
        `;
    } else {
        dcBox.innerHTML = `
            <p style="font-size:13px; color:var(--jq-ivory); margin-bottom:10px;">${daily_challenge.question}</p>
            ${daily_challenge.options.map(o => `
                <button class="choice-btn" style="padding:8px 12px; font-size:12px;" onclick="submitDailyChallenge('${o.id}')">${o.text}</button>
            `).join('')}
        `;
    }

    // Missions Grid
    const mGrid = document.getElementById('missions-grid');
    mGrid.innerHTML = missions.map(m => `
        <div class="mission-card ${m.status === 'completed' ? 'completed' : ''}" onclick="openMission('${m.id}')">
            <div>
                <div class="mission-meta">
                    <span>#${m.order_index} • ${m.location_name}</span>
                    <span class="status-pill status-${m.status}">${m.status.replace('_', ' ')}</span>
                </div>
                <div class="mission-title">${m.title}</div>
                <div class="mission-desc">${m.summary}</div>
            </div>
            <div style="display:flex; justify-content:space-between; align-items:center; font-size:11.5px; color:var(--jq-gold);">
                <span>${m.difficulty} • +${m.xp_reward} XP</span>
                <span>${m.status === 'completed' ? 'Replay / Review →' : 'Investigate →'}</span>
            </div>
        </div>
    `).join('');

    // Achievements
    const bGrid = document.getElementById('badges-grid');
    bGrid.innerHTML = achievements.map(a => `
        <div class="badge-item ${a.unlocked ? 'unlocked' : ''}" title="${a.description}">
            <div style="font-size:26px; margin-bottom:4px;">${a.icon}</div>
            <div style="font-size:12px; font-weight:700; color:var(--jq-ivory);">${a.name}</div>
            <div style="font-size:10px; color:var(--jq-muted); margin-top:2px;">${a.unlocked ? 'Unlocked' : `+${a.xp_bonus} XP`}</div>
        </div>
    `).join('');

    // Learning History
    const lBox = document.getElementById('learning-history-box');
    if (!learning_history.length) {
        lBox.innerHTML = `<p style="font-size:12.5px; color:var(--jq-muted);">Start a mission or use the AI Case Simulator to build your legal learning log.</p>`;
    } else {
        lBox.innerHTML = learning_history.slice(0, 5).map(h => `
            <div style="padding:8px 0; border-bottom:1px solid rgba(255,255,255,0.06); font-size:12px;">
                <div style="display:flex; justify-content:space-between; color:var(--jq-gold);">
                    <strong>${h.topic}</strong>
                    <span>+${h.xp_awarded} XP</span>
                </div>
                <div style="color:var(--jq-muted); font-size:11.5px; margin-top:2px;">${h.summary || ''}</div>
            </div>
        `).join('');
    }
}

async function submitDailyChallenge(optionId) {
    const res = await fetch('/api/game/daily-challenge', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ option_id: optionId })
    });
    const json = await res.json();
    if (json.status === 'success') {
        showQuestToast(`${json.correct ? '✅ Correct!' : '💡 Good try!'} +${json.xp_gained} XP — ${json.explanation}`);
        loadQuestDashboard();
    }
}

function renderWorldMap() {
    const board = document.getElementById('world-map-board');
    if (!board || !questState) return;
    const { map_locations, missions } = questState;
    const existingPins = board.querySelectorAll('.map-pin');
    existingPins.forEach(p => p.remove());

    map_locations.forEach(loc => {
        const locMissions = missions.filter(m => loc.mission_ids.includes(m.id));
        const allDone = locMissions.length > 0 && locMissions.every(m => m.status === 'completed');
        const pin = document.createElement('div');
        pin.className = `map-pin ${allDone ? 'done' : ''}`;
        pin.style.left = `${loc.x}%`;
        pin.style.top = `${loc.y}%`;
        pin.innerHTML = `
            <div style="font-size:22px;">${loc.icon}</div>
            <div style="font-size:11.5px; font-weight:700; color:var(--jq-ivory); margin-top:2px;">${loc.name}</div>
            <div style="font-size:10px; color:${allDone ? 'var(--jq-emerald)' : 'var(--jq-gold)'};">
                ${locMissions.length} Mission(s) ${allDone ? '✓' : '• Open'}
            </div>
        `;
        pin.onclick = () => selectMapLocation(loc, locMissions);
        board.appendChild(pin);
    });
}

function selectMapLocation(loc, locMissions) {
    const panel = document.getElementById('map-location-detail');
    panel.innerHTML = `
        <div style="display:flex; justify-content:space-between; align-items:start; flex-wrap:wrap; gap:12px;">
            <div>
                <div style="font-size:11px; color:var(--jq-gold); letter-spacing:1px;">${loc.topic.toUpperCase()}</div>
                <h3 style="font-family:'Cinzel', serif; color:var(--jq-ivory); margin:4px 0;">${loc.icon} ${loc.name}</h3>
                <p style="font-size:13px; color:var(--jq-muted);">${loc.description}</p>
            </div>
            <div style="display:flex; gap:8px; flex-wrap:wrap;">
                ${locMissions.map(m => `
                    <button class="jq-btn-primary" onclick="openMission('${m.id}')">Play: ${m.title}</button>
                `).join('')}
            </div>
        </div>
    `;
}

// --- Mission Playroom & Branching Engine ---
async function openMission(missionId, restart = false) {
    const res = await fetch(`/api/game/missions/${missionId}/start`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ restart })
    });
    const json = await res.json();
    if (json.status !== 'success') return;

    activeMission = json.mission;
    activeMissionState = json.state;

    ['tab-command', 'tab-map', 'tab-simulator', 'tab-beyond'].forEach(id => {
        document.getElementById(id).classList.add('hidden');
    });
    document.getElementById('mission-playroom').classList.remove('hidden');

    document.getElementById('pr-title').innerText = activeMission.title;
    document.getElementById('pr-loc').innerText = `${activeMission.location_name} • ${activeMission.difficulty}`;
    document.getElementById('pr-restart-btn').onclick = () => openMission(activeMission.id, true);
    updateTrustMeter(activeMissionState.trust_score);

    renderMissionNode(json.node);
    renderEvidenceBoard();

    const compMsgs = document.getElementById('companion-msgs');
    compMsgs.innerHTML = `
        <div class="bubble ai">
            <strong>AI Justice Companion (Game Mode)</strong><br>
            Welcome to <em>${activeMission.title}</em>! Ask me for hints, legal concepts, or help understanding any evidence document.
        </div>
    `;
}

function updateTrustMeter(score) {
    document.getElementById('pr-trust').innerText = `Trust & Readiness: ${score}%`;
}

function renderMissionNode(node) {
    const box = document.getElementById('pr-dialogue-box');
    if (node.is_terminal) {
        box.innerHTML = `
            <div style="font-size:11px; color:var(--jq-emerald); font-weight:700; letter-spacing:1px;">MISSION COMPLETE — ${node.outcome_type.toUpperCase()}</div>
            <h3 style="font-family:'Cinzel', serif; color:var(--jq-ivory); margin:6px 0;">${node.speaker}</h3>
            <p style="font-size:14px; line-height:1.65; color:var(--jq-ivory); margin-bottom:14px;">${node.dialogue}</p>
            <div style="background:rgba(212,175,55,0.1); border-left:3px solid var(--jq-gold); padding:12px; border-radius:8px; font-size:13px; color:var(--jq-ivory); margin-bottom:16px;">
                <strong>📚 Learning Summary:</strong><br>${node.learning_summary}
            </div>
            <div style="display:flex; gap:10px; flex-wrap:wrap;">
                <button class="jq-btn-primary" onclick="exitPlayroom()">Return to Command Deck</button>
                <button class="jq-btn-outline" onclick="openMission('${activeMission.id}', true)">Replay Mission</button>
            </div>
        `;
        return;
    }

    box.innerHTML = `
        <div style="font-size:11px; color:var(--jq-gold); font-weight:700; letter-spacing:1px;">${node.speaker.toUpperCase()}</div>
        <p style="font-size:14.5px; line-height:1.65; color:var(--jq-ivory); margin:10px 0 14px;">${node.dialogue}</p>
        <div>
            ${(node.choices || []).map(c => `
                <button class="choice-btn" onclick="makeDecision('${c.id}')">▸ ${c.text}</button>
            `).join('')}
        </div>
    `;
}

async function makeDecision(choiceId) {
    const res = await fetch(`/api/game/missions/${activeMission.id}/decide`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ choice_id: choiceId })
    });
    const json = await res.json();
    if (json.status !== 'success') return;

    updateTrustMeter(json.trust_score);
    if (json.xp_gained > 0) {
        showQuestToast(`✨ +${json.xp_gained} Justice XP earned!`);
    }
    if (json.newly_unlocked && json.newly_unlocked.length) {
        json.newly_unlocked.forEach(a => showQuestToast(`🏅 Achievement Unlocked: <strong>${a.name}</strong> (+${a.xp_bonus} XP)`));
    }
    renderMissionNode(json.node);
}

function renderEvidenceBoard() {
    const board = document.getElementById('pr-evidence-board');
    const found = activeMissionState.discovered_evidence || [];
    board.innerHTML = activeMission.evidence.map(ev => `
        <div class="jq-glass" style="margin-bottom:14px; padding:16px;">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
                <div>
                    <span style="font-size:10px; color:var(--jq-gold); text-transform:uppercase;">${ev.doc_type}</span>
                    <h4 style="color:var(--jq-ivory); font-size:15px;">📄 ${ev.title}</h4>
                </div>
                <div style="display:flex; gap:8px;">
                    <button class="jq-btn-outline" onclick="simplifyEvidence('${ev.id}')">✨ Simplify with AI</button>
                    <button class="jq-btn-outline" onclick="askCompanionAboutDoc('${ev.title}')">🤖 Ask AI</button>
                </div>
            </div>
            <div class="evidence-doc">${ev.content}</div>
            <div id="ev-ai-${ev.id}" class="hidden" style="margin:8px 0; padding:10px; background:rgba(212,175,55,0.1); border-radius:8px; font-size:12.5px; color:var(--jq-ivory);"></div>
            <div style="margin-top:8px;">
                <span style="font-size:11px; color:var(--jq-muted);">Inspect & Highlight Key Clues:</span><br>
                ${ev.key_clues.map(cl => {
                    const isFound = found.includes(cl.id);
                    return `<button class="clue-chip ${isFound ? 'found' : ''}" id="clue-${cl.id}" onclick="discoverClue('${cl.id}')">
                        ${isFound ? '✅' : '🔍'} ${cl.label}
                    </button>`;
                }).join('')}
            </div>
        </div>
    `).join('');
}

async function discoverClue(clueId) {
    const res = await fetch(`/api/game/missions/${activeMission.id}/discover`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ clue_id: clueId })
    });
    const json = await res.json();
    if (json.status === 'success') {
        activeMissionState.discovered_evidence = json.discovered_evidence;
        renderEvidenceBoard();
        const msg = json.xp_gained > 0
            ? `🔍 Clue Added to Board (+${json.xp_gained} XP): ${json.clue.explanation}`
            : `🔍 Clue Verified: ${json.clue.explanation}`;
        showQuestToast(msg);
        if (json.newly_unlocked && json.newly_unlocked.length) {
            json.newly_unlocked.forEach(a => showQuestToast(`🏅 Achievement Unlocked: <strong>${a.name}</strong>`));
        }
    }
}

async function simplifyEvidence(evidenceId) {
    const outBox = document.getElementById(`ev-ai-${evidenceId}`);
    outBox.classList.remove('hidden');
    outBox.innerHTML = '⏳ Simplifying document with NyayaSetu AI...';

    const res = await fetch(`/api/game/missions/${activeMission.id}/simplify-evidence`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ evidence_id: evidenceId, language: typeof currentLang !== 'undefined' ? currentLang : 'en' })
    });
    const json = await res.json();
    if (json.status === 'success') {
        outBox.innerHTML = `<strong>✨ AI Plain-Language Summary (+${json.xp_gained} XP):</strong><br>${json.summary.replace(/\n/g, '<br>')}`;
    } else {
        outBox.innerHTML = 'Could not simplify document right now.';
    }
}

function askCompanionAboutDoc(title) {
    const inp = document.getElementById('companion-inp');
    inp.value = `Explain the key legal points and risks in "${title}" for this mission.`;
    sendCompanionQuery();
}

async function sendCompanionQuery() {
    const inp = document.getElementById('companion-inp');
    const q = inp.value.trim();
    if (!q) return;
    inp.value = '';

    const msgs = document.getElementById('companion-msgs');
    msgs.innerHTML += `<div class="bubble user">${q}</div>`;
    const aiDiv = document.createElement('div');
    aiDiv.className = 'bubble ai';
    aiDiv.innerText = 'Consulting legal knowledge base...';
    msgs.appendChild(aiDiv);
    msgs.scrollTop = msgs.scrollHeight;

    const res = await fetch('/api/game/companion', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            question: q,
            mission_id: activeMission ? activeMission.id : null,
            language: typeof currentLang !== 'undefined' ? currentLang : 'en'
        })
    });
    const json = await res.json();
    if (json.status === 'success') {
        aiDiv.innerHTML = `
            ${json.answer.replace(/\n/g, '<br>')}
            ${json.reference_snippet ? `<details style="margin-top:8px; font-size:11px; color:var(--jq-muted);"><summary>📚 View Retrieved Legal Reference</summary><div style="margin-top:4px;">${json.reference_snippet}...</div></details>` : ''}
        `;
    } else {
        aiDiv.innerText = 'Error reaching AI Justice Companion.';
    }
    msgs.scrollTop = msgs.scrollHeight;
}

function exitPlayroom() {
    document.getElementById('mission-playroom').classList.add('hidden');
    showQuestTab('tab-command');
    loadQuestDashboard();
}

// --- Adaptive AI Case Simulator ---
async function loadSimulatorScenarios() {
    const res = await fetch('/api/game/simulator/scenarios');
    const json = await res.json();
    if (json.status !== 'success') return;

    const list = document.getElementById('sim-scenario-list');
    list.innerHTML = json.scenarios.map((s, idx) => `
        <button class="jq-nav-btn ${idx === 0 ? 'active' : ''}" onclick="selectSimScenario('${s.id}', '${s.title.replace(/'/g, "\\'")}', '${s.situation.replace(/'/g, "\\'")}', this)">
            ${s.title}
        </button>
    `).join('');

    if (json.scenarios.length) {
        const first = json.scenarios[0];
        activeSimScenarioId = first.id;
        document.getElementById('sim-situation-box').innerHTML = `
            <div style="font-size:11px; color:var(--jq-gold);">${first.category.toUpperCase()}</div>
            <h3 style="font-family:'Cinzel', serif; color:var(--jq-ivory); margin:4px 0;">${first.title}</h3>
            <p style="font-size:13.5px; color:var(--jq-ivory); line-height:1.6;">${first.situation}</p>
        `;
    }
}

function selectSimScenario(id, title, situation, btn) {
    activeSimScenarioId = id;
    document.querySelectorAll('#sim-scenario-list .jq-nav-btn').forEach(b => b.classList.remove('active'));
    if (btn) btn.classList.add('active');
    document.getElementById('sim-situation-box').innerHTML = `
        <h3 style="font-family:'Cinzel', serif; color:var(--jq-ivory); margin:4px 0;">${title}</h3>
        <p style="font-size:13.5px; color:var(--jq-ivory); line-height:1.6;">${situation}</p>
    `;
    document.getElementById('sim-eval-result').classList.add('hidden');
}

async function askSimulatorQuestion() {
    const inp = document.getElementById('sim-q-inp');
    const q = inp.value.trim();
    if (!q || !activeSimScenarioId) return;
    const out = document.getElementById('sim-qa-out');
    out.classList.remove('hidden');
    out.innerHTML = '⏳ Retrieving RAG legal context...';

    const res = await fetch('/api/game/simulator/ask', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ scenario_id: activeSimScenarioId, question: q })
    });
    const json = await res.json();
    if (json.status === 'success') {
        out.innerHTML = `
            <strong>🤖 Simulator Assistant:</strong><br>${json.answer.replace(/\n/g, '<br>')}
            ${json.reference_snippet ? `<div style="margin-top:8px; font-size:11px; color:var(--jq-muted);">Source Excerpt: ${json.reference_snippet}...</div>` : ''}
        `;
    }
}

async function submitSimulatorEvaluation() {
    const ans = document.getElementById('sim-eval-inp').value.trim();
    if (!ans || !activeSimScenarioId) return;
    const box = document.getElementById('sim-eval-result');
    box.classList.remove('hidden');
    box.innerHTML = '⏳ Evaluating against expert-reviewed legal criteria...';

    const res = await fetch('/api/game/simulator/evaluate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ scenario_id: activeSimScenarioId, answer: ans })
    });
    const json = await res.json();
    if (json.status !== 'success') {
        box.innerHTML = `<span style="color:var(--jq-crimson)">${json.message}</span>`;
        return;
    }

    box.innerHTML = `
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
            <strong style="color:var(--jq-gold); font-size:15px;">📊 Evaluation Score: ${json.score_pct}% (+${json.xp_gained} XP)</strong>
        </div>
        <div style="margin-bottom:10px;">
            <strong style="color:var(--jq-emerald);">✅ Concepts Covered:</strong>
            ${json.matched.length ? json.matched.map(m => `<div style="font-size:12.5px; margin-top:4px;">• <strong>${m.concept}:</strong> ${m.feedback}</div>`).join('') : '<div style="font-size:12px; color:var(--jq-muted);">None matched yet.</div>'}
        </div>
        <div style="margin-bottom:10px;">
            <strong style="color:var(--jq-amber);">⚠️ Knowledge Gaps Identified:</strong>
            ${json.gaps.length ? json.gaps.map(g => `<div style="font-size:12.5px; margin-top:4px;">• <strong>${g.concept}:</strong> ${g.feedback}</div>`).join('') : '<div style="font-size:12px; color:var(--jq-emerald);">Great job — no major gaps detected!</div>'}
        </div>
        <div style="background:rgba(255,255,255,0.04); padding:10px; border-radius:8px; font-size:12.5px; margin-bottom:12px;">
            <strong>🧠 AI Reasoning:</strong><br>${json.ai_reasoning.replace(/\n/g, '<br>')}
        </div>
        ${json.recommended_mission ? `
            <button class="jq-btn-primary" onclick="openMission('${json.recommended_mission.id}')">
                🎯 Adaptive Next Mission: ${json.recommended_mission.title}
            </button>
        ` : ''}
    `;
    loadQuestDashboard();
}

// --- Beyond the Game ---
async function loadBeyondTheGame() {
    const res = await fetch('/api/game/beyond');
    const json = await res.json();
    if (json.status !== 'success') return;

    const { impact, portals } = json;
    document.getElementById('beyond-impact-row').innerHTML = `
        <div class="stat-card"><div class="stat-val">${impact.missions_completed}</div><div class="stat-lbl">Missions Completed</div></div>
        <div class="stat-card"><div class="stat-val">${impact.concepts_learned_count}</div><div class="stat-lbl">Legal Concepts Learned</div></div>
        <div class="stat-card"><div class="stat-val">${impact.documents_understood}</div><div class="stat-lbl">Documents Understood</div></div>
        <div class="stat-card"><div class="stat-val">${impact.portals_available}</div><div class="stat-lbl">Official Portals</div></div>
    `;

    document.getElementById('beyond-portals-grid').innerHTML = portals.map(p => `
        <div class="jq-glass">
            <div style="font-size:11px; color:var(--jq-gold); font-weight:700;">${p.category.toUpperCase()} • HELPLINE: ${p.helpline}</div>
            <h4 style="font-family:'Cinzel', serif; color:var(--jq-ivory); margin:6px 0;">${p.name}</h4>
            <p style="font-size:12.5px; color:var(--jq-muted); line-height:1.5; margin-bottom:12px;">${p.description}</p>
            <a href="${p.url}" target="_blank" rel="noopener noreferrer" class="jq-btn-outline" style="text-decoration:none; display:inline-block;">Visit Official Portal ↗</a>
        </div>
    `).join('');
}

window.addEventListener('DOMContentLoaded', () => {
    if (typeof AUTHENTICATED !== 'undefined' && AUTHENTICATED) {
        switchAppMode('quest');
    }
});
