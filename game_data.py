"""
NyayaSetu: Justice Quest — Game Data, Missions, Branching Graph, Map & Simulator Scenarios.
All characters, companies, and case details are purely fictional for educational simulation.
"""

LEVELS = [
    {"level": 1, "title": "CITIZEN", "min_xp": 0, "desc": "Basic legal awareness"},
    {"level": 2, "title": "OBSERVER", "min_xp": 150, "desc": "Identifying legal problems"},
    {"level": 3, "title": "INVESTIGATOR", "min_xp": 350, "desc": "Examining evidence and documents"},
    {"level": 4, "title": "NAVIGATOR", "min_xp": 600, "desc": "Understanding legal procedures"},
    {"level": 5, "title": "RIGHTS DEFENDER", "min_xp": 900, "desc": "Understanding legal remedies and assistance"},
    {"level": 6, "title": "JUSTICE CHAMPION", "min_xp": 1300, "desc": "Demonstrating advanced legal awareness"},
]

ACHIEVEMENTS = [
    {
        "id": "rights_defender",
        "name": "Rights Defender",
        "description": "Complete your first mission and stand up for lawful rights.",
        "icon": "🛡️",
        "xp_bonus": 50,
        "criteria_type": "missions_1"
    },
    {
        "id": "evidence_detective",
        "name": "Evidence Detective",
        "description": "Discover 5 or more key clues across investigation boards.",
        "icon": "🔍",
        "xp_bonus": 60,
        "criteria_type": "evidence_5"
    },
    {
        "id": "procedure_pro",
        "name": "Procedure Pro",
        "description": "Successfully decode and simplify a legal notice in Mission 3.",
        "icon": "📜",
        "xp_bonus": 75,
        "criteria_type": "mission_m3_legal_notice"
    },
    {
        "id": "consumer_guardian",
        "name": "Consumer Guardian",
        "description": "Resolve the fake online seller investigation in Mission 2.",
        "icon": "🛒",
        "xp_bonus": 60,
        "criteria_type": "mission_m2_fake_seller"
    },
    {
        "id": "cyber_safety_expert",
        "name": "Cyber Safety Expert",
        "description": "Complete the stolen identity cybercrime mission.",
        "icon": "🔐",
        "xp_bonus": 75,
        "criteria_type": "mission_m4_stolen_identity"
    },
    {
        "id": "constitutional_explorer",
        "name": "Constitutional Explorer",
        "description": "Explore Fundamental Rights and remedies in Mission 8.",
        "icon": "⚖️",
        "xp_bonus": 100,
        "criteria_type": "mission_m8_know_your_rights"
    },
    {
        "id": "justice_champion",
        "name": "Justice Champion",
        "description": "Complete all 8 Justice Quest missions.",
        "icon": "🏆",
        "xp_bonus": 200,
        "criteria_type": "missions_8"
    },
    {
        "id": "knowledge_seeker",
        "name": "Knowledge Seeker",
        "description": "Complete an Adaptive AI Case Simulator evaluation or 3 learning sessions.",
        "icon": "📚",
        "xp_bonus": 60,
        "criteria_type": "simulator_or_3_topics"
    },
]

MAP_LOCATIONS = [
    {
        "id": "labour_centre",
        "name": "Labour Rights Centre",
        "icon": "🏭",
        "x": 18, "y": 28,
        "topic": "Wage & Employment Protections",
        "description": "Learn about employment contracts, unpaid wage remedies, and Labour Commissioner grievances.",
        "mission_ids": ["m1_unpaid_salary"]
    },
    {
        "id": "consumer_district",
        "name": "Consumer Rights District",
        "icon": "🛍️",
        "x": 45, "y": 22,
        "topic": "E-Commerce & Consumer Protection Act, 2019",
        "description": "Investigate unfair trade practices, invoices, and National Consumer Helpline remedies.",
        "mission_ids": ["m2_fake_seller"]
    },
    {
        "id": "doc_hub",
        "name": "Legal Documentation Hub",
        "icon": "📑",
        "x": 74, "y": 26,
        "topic": "Decoding Legal Notices & Deadlines",
        "description": "Examine formal notices, limitation periods, and use AI simplification safely.",
        "mission_ids": ["m3_legal_notice"]
    },
    {
        "id": "cyber_zone",
        "name": "Cyber Safety Zone",
        "icon": "🛡️",
        "x": 26, "y": 60,
        "topic": "Identity Theft & Cybercrime Reporting (1930)",
        "description": "Trace digital footprints, preserve electronic evidence, and learn official cyber reporting.",
        "mission_ids": ["m4_stolen_identity"]
    },
    {
        "id": "legal_aid_centre",
        "name": "Legal Aid Centre",
        "icon": "🏛️",
        "x": 52, "y": 54,
        "topic": "Tenancy Disputes & Free Legal Aid (NALSA)",
        "description": "Explore rental agreements, mediation, Lok Adalat, and free legal services.",
        "mission_ids": ["m5_rental_deposit"]
    },
    {
        "id": "family_property_court",
        "name": "Family & Property Court",
        "icon": "🤝",
        "x": 78, "y": 62,
        "topic": "Safety Protections, POSH & Inheritance Rights",
        "description": "Navigate sensitive harassment support and lawful family property dispute resolution.",
        "mission_ids": ["m6_silence_not_consent", "m7_property_dispute"]
    },
    {
        "id": "constitution_avenue",
        "name": "Constitution Avenue",
        "icon": "🇮🇳",
        "x": 50, "y": 82,
        "topic": "Fundamental Rights & Constitutional Remedies",
        "description": "Understand Articles 14, 19, 21, and writ remedies under Articles 32 and 226.",
        "mission_ids": ["m8_know_your_rights"]
    },
]

MISSIONS = {
    "m1_unpaid_salary": {
        "id": "m1_unpaid_salary",
        "order_index": 1,
        "title": "The Unpaid Salary",
        "location_id": "labour_centre",
        "location_name": "Labour Rights Centre",
        "difficulty": "Beginner",
        "xp_reward": 120,
        "summary": "A private company has failed to pay Aarav for two months. Investigate employment records and explore lawful grievance mechanisms.",
        "characters": [
            {"name": "Aarav Sharma", "role": "Junior Technician (Fictional)", "avatar": "👷"},
            {"name": "Meera Nair", "role": "HR Manager, ApexFab Pvt Ltd (Fictional)", "avatar": "💼"}
        ],
        "legal_concepts": ["Payment of Wages", "Written Notice & Records", "Labour Commissioner Grievance", "Code on Wages"],
        "evidence": [
            {
                "id": "ev_m1_offer",
                "title": "Employment Offer Letter",
                "doc_type": "Employment Record",
                "content": (
                    "APEXFAB SOLUTIONS PVT. LTD. (Fictional)\n"
                    "Date: 10 January 2025\n"
                    "To: Aarav Sharma\n"
                    "Clause 3 (Compensation): Monthly gross salary of ₹28,000/- payable on or before the 7th of every succeeding month.\n"
                    "Clause 8 (Notice): Either party may terminate with 30 days written notice."
                ),
                "key_clues": [
                    {"id": "clue_m1_paydate", "label": "Salary Due Date (7th of Month)", "text": "payable on or before the 7th of every succeeding month", "explanation": "Establishes a clear contractual due date for wage payment.", "xp": 20},
                    {"id": "clue_m1_amount", "label": "Agreed Wage (₹28,000/month)", "text": "Monthly gross salary of ₹28,000/-", "explanation": "Quantifies the exact unpaid arrears for two months (₹56,000).", "xp": 15}
                ]
            },
            {
                "id": "ev_m1_logs",
                "title": "Biometric Attendance & Bank Statement",
                "doc_type": "Supporting Evidence",
                "content": (
                    "ATTENDANCE SUMMARY: Sept 2025 — 24/24 working days present. Oct 2025 — 25/25 working days present.\n"
                    "BANK STATEMENT (Aarav Sharma): Last salary credit ₹28,000 received on 07 Sept 2025 (for August). "
                    "No credits in October or November 2025. WhatsApp from HR: 'Cashflow tight, wait indefinitely.'"
                ),
                "key_clues": [
                    {"id": "clue_m1_attendance", "label": "Full Attendance Proof", "text": "Sept 2025 — 24/24 working days present. Oct 2025 — 25/25 working days present", "explanation": "Refutes any employer claim of unauthorized absence.", "xp": 20}
                ]
            }
        ],
        "start_node": "intro",
        "nodes": {
            "intro": {
                "speaker": "Aarav Sharma",
                "dialogue": "My employer hasn't paid my ₹28,000 salary for September and October. HR keeps telling me on calls to 'wait indefinitely'. I have rent due. What should I do first?",
                "choices": [
                    {
                        "id": "c_m1_quit_verbally",
                        "text": "Stop going to work immediately without any written message.",
                        "trust_delta": -10,
                        "xp": 10,
                        "next_node": "branch_abandonment"
                    },
                    {
                        "id": "c_m1_gather_docs",
                        "text": "Inspect the Offer Letter, attendance logs, and bank statement before acting.",
                        "trust_delta": 15,
                        "xp": 25,
                        "next_node": "branch_evidence_ready"
                    },
                    {
                        "id": "c_m1_social_media",
                        "text": "Post angry accusations naming the HR manager online.",
                        "trust_delta": -15,
                        "xp": 5,
                        "next_node": "branch_defamation_risk"
                    }
                ]
            },
            "branch_abandonment": {
                "speaker": "AI Justice Companion",
                "dialogue": "Walking out without written record allows the company to allege 'absconding' or breach of notice period! Let's secure proof of your work and send a formal written demand first.",
                "choices": [
                    {
                        "id": "c_m1_recover_docs",
                        "text": "Download attendance logs, bank statements, and send a polite written salary demand via email.",
                        "trust_delta": 15,
                        "xp": 20,
                        "next_node": "branch_evidence_ready"
                    }
                ]
            },
            "branch_defamation_risk": {
                "speaker": "AI Justice Companion",
                "dialogue": "Publicly naming individuals with unproven accusations can invite defamation countersuits and distract from your wage claim. Lawful written records are far stronger.",
                "choices": [
                    {
                        "id": "c_m1_pivot_lawful",
                        "text": "Step back, compile your offer letter and bank statement, and use formal channels.",
                        "trust_delta": 10,
                        "xp": 15,
                        "next_node": "branch_evidence_ready"
                    }
                ]
            },
            "branch_evidence_ready": {
                "speaker": "Meera Nair (HR)",
                "dialogue": "Aarav, we received your formal email requesting ₹56,000 in arrears. The company says it can only pay next quarter unless you sign a 'Voluntary Resignation & Full Settlement' waiving dues.",
                "choices": [
                    {
                        "id": "c_m1_sign_waiver",
                        "text": "Sign the waiver just to avoid conflict.",
                        "trust_delta": -15,
                        "xp": 10,
                        "next_node": "outcome_waived"
                    },
                    {
                        "id": "c_m1_refuse_and_escalate",
                        "text": "Decline signing any waiver of unpaid wages; send a formal demand/legal notice and approach the Labour Commissioner (or Samadhan portal).",
                        "trust_delta": 20,
                        "xp": 40,
                        "next_node": "outcome_lawful_remedy"
                    }
                ]
            },
            "outcome_waived": {
                "is_terminal": True,
                "outcome_type": "cautionary",
                "speaker": "Mission Debrief",
                "dialogue": "Signing a 'Full and Final Settlement' waiver can make recovering unpaid wages much harder. Never sign away earned wages under pressure.",
                "learning_summary": "Key Takeaway: Preserve your offer letter, attendance, and bank statements. Never sign a waiver of earned wages. Approach the Labour Commissioner or Samadhan portal for lawful wage recovery.",
                "xp_bonus": 40
            },
            "outcome_lawful_remedy": {
                "is_terminal": True,
                "outcome_type": "success",
                "speaker": "Mission Debrief",
                "dialogue": "Well done! Backed by your offer letter, attendance logs, and written demand, the Labour Officer issued a conciliation notice. ApexFab agreed to clear the ₹56,000 arrears.",
                "learning_summary": "Under Indian labour principles (Payment of Wages Act / Code on Wages), earned wages cannot be arbitrarily withheld. Document attendance, send a written demand, and file a grievance with the Labour Commissioner or Samadhan portal.",
                "xp_bonus": 80
            }
        }
    },

    "m2_fake_seller": {
        "id": "m2_fake_seller",
        "order_index": 2,
        "title": "The Fake Online Seller",
        "location_id": "consumer_district",
        "location_name": "Consumer Rights District",
        "difficulty": "Beginner",
        "xp_reward": 130,
        "summary": "Priya ordered a branded tablet online and received a brick-filled box. Investigate invoices, digital evidence, and consumer grievance options.",
        "characters": [
            {"name": "Priya Menon", "role": "College Student (Fictional)", "avatar": "🎓"},
            {"name": "QuickMart Support", "role": "E-Commerce Marketplace (Fictional)", "avatar": "📦"}
        ],
        "legal_concepts": ["Consumer Protection Act, 2019", "E-Commerce Rules", "National Consumer Helpline (1915)", "E-Daakhil"],
        "evidence": [
            {
                "id": "ev_m2_invoice",
                "title": "Tax Invoice & Order Summary",
                "doc_type": "Consumer Invoice",
                "content": (
                    "TAX INVOICE #QM-88421 (Fictional)\n"
                    "Seller: GadgetZone Traders | Platform: QuickMart India\n"
                    "Item: NovaTab Pro 11-inch | Amount Paid: ₹24,999 (UPI Ref: 5123984410)\n"
                    "Delivery Date: 14 Nov 2025 | Return Window: 7 Days"
                ),
                "key_clues": [
                    {"id": "clue_m2_upi", "label": "UPI Transaction & Invoice ID", "text": "Amount Paid: ₹24,999 (UPI Ref: 5123984410)", "explanation": "Proves payment and establishes privity with both seller and marketplace.", "xp": 20},
                    {"id": "clue_m2_window", "label": "7-Day Return Window", "text": "Delivery Date: 14 Nov 2025 | Return Window: 7 Days", "explanation": "Filing a ticket within 7 days prevents the seller from claiming delay.", "xp": 20}
                ]
            },
            {
                "id": "ev_m2_unboxing",
                "title": "Unboxing Video & Chat Transcript",
                "doc_type": "Transaction Evidence",
                "content": (
                    "VIDEO LOG: Continuous unboxing video showing intact shipping label #QM-88421, sealed box opened to reveal two ceramic tiles.\n"
                    "SELLER CHAT: 'No refund! Contact courier yourself.'"
                ),
                "key_clues": [
                    {"id": "clue_m2_video", "label": "Timestamped Unboxing Video", "text": "Continuous unboxing video showing intact shipping label #QM-88421", "explanation": "Strong electronic proof of wrong/missing item upon delivery.", "xp": 20}
                ]
            }
        ],
        "start_node": "intro",
        "nodes": {
            "intro": {
                "speaker": "Priya Menon",
                "dialogue": "I paid ₹24,999 via UPI for a tablet, and the box had ceramic tiles inside! The seller told me to 'contact the courier' and closed my chat. What should I do?",
                "choices": [
                    {
                        "id": "c_m2_give_up",
                        "text": "Accept the loss since the seller closed the chat.",
                        "trust_delta": -10,
                        "xp": 5,
                        "next_node": "branch_delay_risk"
                    },
                    {
                        "id": "c_m2_preserve_and_ticket",
                        "text": "Save the invoice, UPI receipt, and unboxing video, then raise an official grievance on the platform & National Consumer Helpline (1915).",
                        "trust_delta": 20,
                        "xp": 35,
                        "next_node": "branch_escalation"
                    }
                ]
            },
            "branch_delay_risk": {
                "speaker": "AI Justice Companion",
                "dialogue": "Under the Consumer Protection Act, 2019 and E-Commerce Rules, both the seller and platform have grievance officer obligations. Waiting past the return window weakens your position!",
                "choices": [
                    {
                        "id": "c_m2_act_now",
                        "text": "Immediately file a ticket with the platform Grievance Officer and log a complaint on NCH (1915 / consumerhelpline.gov.in).",
                        "trust_delta": 15,
                        "xp": 25,
                        "next_node": "branch_escalation"
                    }
                ]
            },
            "branch_escalation": {
                "speaker": "QuickMart Grievance Desk",
                "dialogue": "We received your NCH docket and unboxing proof. The seller still disputes it, but our Grievance Officer offers a full refund of ₹24,999 or you can pursue E-Daakhil for compensation.",
                "choices": [
                    {
                        "id": "c_m2_accept_refund",
                        "text": "Accept the verified ₹24,999 refund and record the NCH resolution.",
                        "trust_delta": 15,
                        "xp": 40,
                        "next_node": "outcome_resolved"
                    },
                    {
                        "id": "c_m2_edaakhil_know",
                        "text": "Learn how E-Daakhil works in case a seller refuses even after NCH.",
                        "trust_delta": 20,
                        "xp": 45,
                        "next_node": "outcome_resolved"
                    }
                ]
            },
            "outcome_resolved": {
                "is_terminal": True,
                "outcome_type": "success",
                "speaker": "Mission Debrief",
                "dialogue": "Priya recovered her ₹24,999! Preserving the invoice, UPI reference, and unboxing video made the unfair trade practice undeniable.",
                "learning_summary": "Under the Consumer Protection Act, 2019: keep invoices, payment proofs, and unboxing evidence; escalate to the E-Commerce Grievance Officer, National Consumer Helpline (1915), or file online via E-Daakhil.",
                "xp_bonus": 80
            }
        }
    },

    "m3_legal_notice": {
        "id": "m3_legal_notice",
        "order_index": 3,
        "title": "The Mysterious Legal Notice",
        "location_id": "doc_hub",
        "location_name": "Legal Documentation Hub",
        "difficulty": "Intermediate",
        "xp_reward": 160,
        "summary": "A family receives a dense legal notice demanding ₹1,80,000 within 15 days. Inspect the document, simplify it with AI, identify key dates, and choose a lawful response.",
        "characters": [
            {"name": "Ramesh Kulkarni", "role": "Homeowner (Fictional)", "avatar": "🏠"},
            {"name": "Adv. V. Deshmukh", "role": "Sender's Counsel (Fictional)", "avatar": "📜"}
        ],
        "legal_concepts": ["Legal Notice vs Court Summons", "15-Day Reply Window", "Limitation & Burden of Proof", "Written Reply"],
        "evidence": [
            {
                "id": "ev_m3_notice",
                "title": "Formal Legal Notice (Fictional)",
                "doc_type": "Legal Notice",
                "content": (
                    "REGISTERED POST A.D. — LEGAL NOTICE (FICTIONAL)\n"
                    "Dated: 18 November 2025\n"
                    "To: Shri Ramesh Kulkarni, Flat 4B, Lotus Residency.\n"
                    "Subject: Demand for Alleged Renovation Balance of ₹1,80,000/-.\n\n"
                    "Under instructions from my client M/s MetroCraft Interiors, you are hereby called upon to remit "
                    "a sum of ₹1,80,000/- towards purported additional civil works executed in March 2023, together with "
                    "interest @ 18% p.a., within 15 (fifteen) days from receipt of this notice, failing which my client "
                    "shall be constrained to initiate civil proceedings at your risk as to costs.\n"
                    "Note: This is an advocate's demand notice, NOT a court summons."
                ),
                "key_clues": [
                    {"id": "clue_m3_date", "label": "15-Day Reply Deadline", "text": "within 15 (fifteen) days from receipt of this notice", "explanation": "Critical response window to place your denial and facts on record.", "xp": 25},
                    {"id": "clue_m3_not_summons", "label": "Not a Court Summons", "text": "This is an advocate's demand notice, NOT a court summons", "explanation": "A legal notice is a formal demand from a private party's lawyer, not a court order.", "xp": 25},
                    {"id": "clue_m3_old_claim", "label": "2023 Work Claimed in Late 2025", "text": "purported additional civil works executed in March 2023", "explanation": "You should check your 2023 receipts and settlement records; limitation & proof matter.", "xp": 20}
                ]
            }
        ],
        "start_node": "intro",
        "nodes": {
            "intro": {
                "speaker": "Ramesh Kulkarni",
                "dialogue": "We just got a registered letter full of legal jargon demanding ₹1,80,000! My family is panicking—does this mean police or court tomorrow morning?",
                "choices": [
                    {
                        "id": "c_m3_ignore",
                        "text": "Ignore the notice and throw it away.",
                        "trust_delta": -15,
                        "xp": 10,
                        "next_node": "branch_ignored"
                    },
                    {
                        "id": "c_m3_examine_simplify",
                        "text": "Examine the document, use 'Simplify with AI' to decode the jargon, and check the dates.",
                        "trust_delta": 20,
                        "xp": 35,
                        "next_node": "branch_decoded"
                    },
                    {
                        "id": "c_m3_pay_immediately",
                        "text": "Pay ₹1,80,000 immediately out of fear.",
                        "trust_delta": -20,
                        "xp": 5,
                        "next_node": "branch_paid_blindly"
                    }
                ]
            },
            "branch_ignored": {
                "speaker": "AI Justice Companion",
                "dialogue": "Ignoring a legal notice is risky—if a civil suit is filed later, an unanswered notice can be shown as lack of denial. Let's inspect the notice and check what it actually says.",
                "choices": [
                    {
                        "id": "c_m3_inspect_after_ignore",
                        "text": "Inspect the notice now and prepare a factual written reply.",
                        "trust_delta": 10,
                        "xp": 20,
                        "next_node": "branch_decoded"
                    }
                ]
            },
            "branch_paid_blindly": {
                "speaker": "AI Justice Companion",
                "dialogue": "Hold on! An advocate's notice is NOT a court judgment. Paying an unverified claim without checking your 2023 receipts could mean losing ₹1,80,000 unnecessarily.",
                "choices": [
                    {
                        "id": "c_m3_check_first",
                        "text": "Pause payment, simplify the notice, and gather 2023 payment receipts.",
                        "trust_delta": 15,
                        "xp": 20,
                        "next_node": "branch_decoded"
                    }
                ]
            },
            "branch_decoded": {
                "speaker": "Ramesh Kulkarni",
                "dialogue": "That's a huge relief—it's a demand notice with a 15-day reply window, not a court summons! And I found my March 2023 final payment receipt marked 'Settled'. What is our best next step?",
                "choices": [
                    {
                        "id": "c_m3_send_reply",
                        "text": "Send a clear, polite written reply via Registered Post within 15 days attaching the 2023 receipt copy, and consult a legal-aid/advocate if needed.",
                        "trust_delta": 25,
                        "xp": 50,
                        "next_node": "outcome_replied"
                    },
                    {
                        "id": "c_m3_call_threaten",
                        "text": "Call the opposing advocate and argue angrily over the phone.",
                        "trust_delta": -10,
                        "xp": 10,
                        "next_node": "outcome_verbal_error"
                    }
                ]
            },
            "outcome_verbal_error": {
                "is_terminal": True,
                "outcome_type": "cautionary",
                "speaker": "Mission Debrief",
                "dialogue": "Phone arguments leave no formal legal record. Always respond to a written legal notice with a calm, documented written reply.",
                "learning_summary": "Key Takeaway: Never panic over a legal notice. Verify if it is a lawyer's notice or court summons, note the reply deadline, gather receipts, and send a documented written reply.",
                "xp_bonus": 50
            },
            "outcome_replied": {
                "is_terminal": True,
                "outcome_type": "success",
                "speaker": "Mission Debrief",
                "dialogue": "Excellent investigation! By decoding the notice, spotting the 15-day window, and replying in writing with your 2023 settlement proof, the claimant backed down.",
                "learning_summary": "A legal notice is a formal communication, not a court order. Always read deadlines, preserve prior payment proofs, reply in writing (Registered Post/AD), and seek legal aid if unsure.",
                "xp_bonus": 100
            }
        }
    },

    "m4_stolen_identity": {
        "id": "m4_stolen_identity",
        "order_index": 4,
        "title": "The Stolen Identity",
        "location_id": "cyber_zone",
        "location_name": "Cyber Safety Zone",
        "difficulty": "Intermediate",
        "xp_reward": 150,
        "summary": "A student's PAN/Aadhaar details were misused to open a fraudulent loan app account. Investigate digital evidence and learn cybercrime reporting.",
        "characters": [
            {"name": "Ananya Rao", "role": "Engineering Student (Fictional)", "avatar": "💻"},
            {"name": "Cyber Helpline 1930", "role": "Official Cyber Response (Simulated)", "avatar": "🚨"}
        ],
        "legal_concepts": ["Identity Theft (IT Act Sec 66C/66D)", "Cybercrime Portal (cybercrime.gov.in)", "Helpline 1930", "Credit Bureau Dispute"],
        "evidence": [
            {
                "id": "ev_m4_sms",
                "title": "Fraudulent Loan Alert & Credit Report",
                "doc_type": "Digital Evidence",
                "content": (
                    "SMS ALERT: 'Dear Ananya, EMI of ₹4,500 overdue on InstantCash Loan #IC-9921.'\n"
                    "CREDIT REPORT EXCERPT: Unknown loan of ₹45,000 disbursed on 02 Nov 2025 to Bank A/c ending 7741 (not owned by Ananya)."
                ),
                "key_clues": [
                    {"id": "clue_m4_acct", "label": "Unknown Disbursement Account (7741)", "text": "disbursed on 02 Nov 2025 to Bank A/c ending 7741", "explanation": "Shows the funds never went to Ananya's bank account—key proof of identity theft.", "xp": 25},
                    {"id": "clue_m4_loan_id", "label": "Loan Reference #IC-9921", "text": "InstantCash Loan #IC-9921", "explanation": "Essential reference number for cybercrime complaint and lender dispute.", "xp": 20}
                ]
            }
        ],
        "start_node": "intro",
        "nodes": {
            "intro": {
                "speaker": "Ananya Rao",
                "dialogue": "Someone used my leaked KYC photo to take a ₹45,000 loan! I'm getting threatening recovery calls for money I never received.",
                "choices": [
                    {
                        "id": "c_m4_pay_scammer",
                        "text": "Pay ₹4,500 to stop the calls.",
                        "trust_delta": -15,
                        "xp": 5,
                        "next_node": "branch_trap"
                    },
                    {
                        "id": "c_m4_report_1930",
                        "text": "Preserve screenshots/call logs, report immediately on 1930 / cybercrime.gov.in, and file a credit bureau + lender identity-theft dispute.",
                        "trust_delta": 25,
                        "xp": 45,
                        "next_node": "branch_cyber_action"
                    }
                ]
            },
            "branch_trap": {
                "speaker": "AI Justice Companion",
                "dialogue": "Paying a fraudulent demand does not clear your credit record and encourages further extortion. Report identity theft immediately!",
                "choices": [
                    {
                        "id": "c_m4_pivot_report",
                        "text": "Stop paying, gather bank statements showing no receipt, and report on cybercrime.gov.in / 1930.",
                        "trust_delta": 15,
                        "xp": 25,
                        "next_node": "branch_cyber_action"
                    }
                ]
            },
            "branch_cyber_action": {
                "speaker": "Cyber Helpline 1930",
                "dialogue": "Complaint acknowledged! With your acknowledgement number and bank statement proving A/c 7741 isn't yours, what else protects your credit score?",
                "choices": [
                    {
                        "id": "c_m4_cibil_dispute",
                        "text": "Submit the Cybercrime Acknowledgement + bank proof to the lender's Nodal Officer and raise a CIBIL/credit bureau dispute.",
                        "trust_delta": 20,
                        "xp": 40,
                        "next_node": "outcome_cyber_safe"
                    }
                ]
            },
            "outcome_cyber_safe": {
                "is_terminal": True,
                "outcome_type": "success",
                "speaker": "Mission Debrief",
                "dialogue": "Ananya's cyber complaint and credit dispute froze the fraudulent loan and protected her credit profile.",
                "learning_summary": "For identity theft: never pay extortioners, preserve digital evidence, report on cybercrime.gov.in or 1930, and dispute unauthorized loans with the lender's Nodal Officer and credit bureaus.",
                "xp_bonus": 90
            }
        }
    },

    "m5_rental_deposit": {
        "id": "m5_rental_deposit",
        "order_index": 5,
        "title": "The Rental Deposit",
        "location_id": "legal_aid_centre",
        "location_name": "Legal Aid Centre",
        "difficulty": "Intermediate",
        "xp_reward": 140,
        "summary": "A landlord refuses to return a ₹60,000 security deposit after the tenant vacates. Examine the rental agreement and explore dispute-resolution options.",
        "characters": [
            {"name": "Kabir Verma", "role": "Tenant (Fictional)", "avatar": "🔑"},
            {"name": "Mr. Hegde", "role": "Landlord (Fictional)", "avatar": "🏢"}
        ],
        "legal_concepts": ["Rental Agreement Clauses", "Normal Wear and Tear", "Lok Adalat / Mediation", "Written Handover Proof"],
        "evidence": [
            {
                "id": "ev_m5_lease",
                "title": "Leave & License / Rental Agreement",
                "doc_type": "Rental Agreement",
                "content": (
                    "RENTAL AGREEMENT (FICTIONAL)\n"
                    "Security Deposit: ₹60,000/- refundable within 15 days of vacating.\n"
                    "Clause 11: Normal wear and tear excepted; deductions only for documented structural damage or unpaid utility bills."
                ),
                "key_clues": [
                    {"id": "clue_m5_wear", "label": "Normal Wear & Tear Clause", "text": "Normal wear and tear excepted; deductions only for documented structural damage", "explanation": "Landlord cannot deduct arbitrary painting/cleaning charges without agreement or proof.", "xp": 25}
                ]
            }
        ],
        "start_node": "intro",
        "nodes": {
            "intro": {
                "speaker": "Kabir Verma",
                "dialogue": "I vacated my flat on time with zero unpaid bills, and took a video of the clean rooms. Now the landlord refuses to return my ₹60,000 deposit!",
                "choices": [
                    {
                        "id": "c_m5_send_written",
                        "text": "Send a written notice citing Clause 11, attach handover photos/utility receipts, and propose Lok Adalat / Rent Authority mediation.",
                        "trust_delta": 20,
                        "xp": 45,
                        "next_node": "outcome_mediation"
                    },
                    {
                        "id": "c_m5_refuse_keys",
                        "text": "Change the locks without telling anyone.",
                        "trust_delta": -15,
                        "xp": 5,
                        "next_node": "branch_lock_risk"
                    }
                ]
            },
            "branch_lock_risk": {
                "speaker": "AI Justice Companion",
                "dialogue": "Changing locks unlawfully can create trespass or criminal mischief issues. Use your agreement and handover video through lawful mediation.",
                "choices": [
                    {
                        "id": "c_m5_recover",
                        "text": "Return keys with a signed handover receipt and pursue written demand / Lok Adalat.",
                        "trust_delta": 15,
                        "xp": 30,
                        "next_node": "outcome_mediation"
                    }
                ]
            },
            "outcome_mediation": {
                "is_terminal": True,
                "outcome_type": "success",
                "speaker": "Mission Debrief",
                "dialogue": "Faced with Clause 11, utility receipts, and a pre-litigation Lok Adalat notice, the landlord settled and returned ₹58,000 (deducting only a verified ₹2,000 water bill).",
                "learning_summary": "Always take timestamped move-in/move-out videos, get signed key handover receipts, and use Pre-Litigation Lok Adalat or Rent Authorities for fast, low-cost deposit disputes.",
                "xp_bonus": 85
            }
        }
    },

    "m6_silence_not_consent": {
        "id": "m6_silence_not_consent",
        "order_index": 6,
        "title": "Silence Is Not Consent",
        "location_id": "family_property_court",
        "location_name": "Family & Property Court",
        "difficulty": "Intermediate",
        "xp_reward": 150,
        "summary": "A fictional colleague faces workplace harassment and feels pressured to stay silent. Learn about safety, support systems, and legal protections.",
        "characters": [
            {"name": "Sneha Patil", "role": "Design Associate (Fictional)", "avatar": "🌸"},
            {"name": "IC Advisor", "role": "Internal Committee Support (Fictional)", "avatar": "🤝"}
        ],
        "legal_concepts": ["POSH Act, 2013", "Internal Committee (IC)", "Right to Safety & Dignity", "Women's Helpline 181 / SHe-Box"],
        "evidence": [
            {
                "id": "ev_m6_policy",
                "title": "Workplace Safety & POSH Policy Excerpt",
                "doc_type": "Policy & Support Record",
                "content": (
                    "WORKPLACE DIGNITY POLICY (FICTIONAL)\n"
                    "Under the Sexual Harassment of Women at Workplace (Prevention, Prohibition and Redressal) Act, 2013:\n"
                    "1. Every organization with 10+ employees must constitute an Internal Committee (IC).\n"
                    "2. Complaints may be filed in writing within 3 months of the incident (extendable).\n"
                    "3. Strict confidentiality and protection against retaliation apply."
                ),
                "key_clues": [
                    {"id": "clue_m6_ic", "label": "Internal Committee & Non-Retaliation", "text": "Strict confidentiality and protection against retaliation apply", "explanation": "The law protects complainants from workplace retaliation and mandates confidential inquiry.", "xp": 25}
                ]
            }
        ],
        "start_node": "intro",
        "nodes": {
            "intro": {
                "speaker": "Sneha Patil",
                "dialogue": "A senior team lead has been sending me inappropriate late-night messages and threatening my appraisal if I speak up. I feel isolated and scared.",
                "choices": [
                    {
                        "id": "c_m6_prioritize_safety",
                        "text": "Reassure Sneha she is not at fault, preserve message screenshots safely, and explain confidential Internal Committee (IC) & SHe-Box / 181 support.",
                        "trust_delta": 25,
                        "xp": 50,
                        "next_node": "outcome_supported"
                    },
                    {
                        "id": "c_m6_delete_chats",
                        "text": "Tell her to delete the messages and stay quiet to save her job.",
                        "trust_delta": -20,
                        "xp": 5,
                        "next_node": "branch_silence_harm"
                    }
                ]
            },
            "branch_silence_harm": {
                "speaker": "AI Justice Companion",
                "dialogue": "Deleting evidence and staying silent leaves the person vulnerable and unprotected. The POSH Act, 2013 exists specifically to provide safe, confidential redressal.",
                "choices": [
                    {
                        "id": "c_m6_support_now",
                        "text": "Back up all evidence safely and connect with the Internal Committee (IC) or Local Committee / Women's Helpline 181.",
                        "trust_delta": 20,
                        "xp": 35,
                        "next_node": "outcome_supported"
                    }
                ]
            },
            "outcome_supported": {
                "is_terminal": True,
                "outcome_type": "success",
                "speaker": "Mission Debrief",
                "dialogue": "With preserved screenshots and confidential support, Sneha filed a formal IC complaint and received interim workplace protection.",
                "learning_summary": "Safety comes first. Preserve evidence safely, seek confidential help from the Internal Committee (POSH Act, 2013), Local Committee, SHe-Box portal, or Helpline 181.",
                "xp_bonus": 95
            }
        }
    },

    "m7_property_dispute": {
        "id": "m7_property_dispute",
        "order_index": 7,
        "title": "The Property Dispute",
        "location_id": "family_property_court",
        "location_name": "Family & Property Court",
        "difficulty": "Advanced",
        "xp_reward": 160,
        "summary": "Two siblings disagree over an inherited ancestral house. Examine title documents and learn about succession rights and mediation.",
        "characters": [
            {"name": "Vikram & Kavita", "role": "Siblings (Fictional)", "avatar": "🏡"}
        ],
        "legal_concepts": ["Equal Coparcenary Rights", "Registered Title vs Mutation", "Family Mediation", "Partition Suit"],
        "evidence": [
            {
                "id": "ev_m7_deed",
                "title": "Registered Sale Deed & Mutation Extract",
                "doc_type": "Property Document",
                "content": (
                    "REGISTERED SALE DEED (1998) — Owner: Late Shri Harish Rao (intestate, no Will).\n"
                    "MUNICIPAL MUTATION (2024) — Shows only Vikram's name for property tax billing."
                ),
                "key_clues": [
                    {"id": "clue_m7_mutation", "label": "Mutation Is Not Title", "text": "Shows only Vikram's name for property tax billing", "explanation": "Revenue/municipal mutation entries are for tax purposes and do NOT extinguish a co-heir's legal title.", "xp": 30}
                ]
            }
        ],
        "start_node": "intro",
        "nodes": {
            "intro": {
                "speaker": "Kavita",
                "dialogue": "Our father passed away without a Will. My brother says because his name is on the municipal tax bill (mutation), I have no share in the house. Is that true?",
                "choices": [
                    {
                        "id": "c_m7_explain_equal",
                        "text": "Explain that tax mutation does not confer exclusive ownership; Class-I legal heirs have equal rights, and suggest family mediation first.",
                        "trust_delta": 25,
                        "xp": 50,
                        "next_node": "outcome_partition_resolved"
                    },
                    {
                        "id": "c_m7_concede",
                        "text": "Agree that whoever pays the tax owns the property.",
                        "trust_delta": -15,
                        "xp": 5,
                        "next_node": "branch_myth"
                    }
                ]
            },
            "branch_myth": {
                "speaker": "AI Justice Companion",
                "dialogue": "That's a common myth! Under Indian succession law, mutation is only a fiscal record for tax collection, not proof of exclusive title.",
                "choices": [
                    {
                        "id": "c_m7_correct_path",
                        "text": "Verify the registered sale deed, obtain a Legal Heir Certificate, and propose mediated settlement or partition.",
                        "trust_delta": 15,
                        "xp": 30,
                        "next_node": "outcome_partition_resolved"
                    }
                ]
            },
            "outcome_partition_resolved": {
                "is_terminal": True,
                "outcome_type": "success",
                "speaker": "Mission Debrief",
                "dialogue": "Understanding that mutation is not title helped both siblings reach a fair mediated family settlement without years of bitter litigation.",
                "learning_summary": "Key Takeaway: Revenue mutation is not ownership. Daughters and sons have equal inheritance rights in intestate property. Mediation and Legal Aid help resolve family disputes amicably.",
                "xp_bonus": 100
            }
        }
    },

    "m8_know_your_rights": {
        "id": "m8_know_your_rights",
        "order_index": 8,
        "title": "Know Your Rights",
        "location_id": "constitution_avenue",
        "location_name": "Constitution Avenue",
        "difficulty": "Advanced",
        "xp_reward": 180,
        "summary": "A citizen's peaceful public kiosk permit is arbitrarily cancelled without a hearing. Explore Fundamental Rights and Constitutional remedies.",
        "characters": [
            {"name": "Farhan Siddiqui", "role": "Community Organizer (Fictional)", "avatar": "🇮🇳"}
        ],
        "legal_concepts": ["Article 14 (Equality & Non-Arbitrariness)", "Article 19 (Expression & Assembly)", "Article 21 (Life & Livelihood)", "Articles 32 & 226 (Writ Remedies)"],
        "evidence": [
            {
                "id": "ev_m8_order",
                "title": "Municipal Cancellation Order",
                "doc_type": "Administrative Order",
                "content": (
                    "MUNICIPAL ORDER #MC-402 (FICTIONAL)\n"
                    "The community book-exchange kiosk permit of Farhan Siddiqui is hereby cancelled with immediate effect. "
                    "No prior show-cause notice or reasons recorded."
                ),
                "key_clues": [
                    {"id": "clue_m8_natural_justice", "label": "No Show-Cause Notice (Audi Alteram Partem)", "text": "No prior show-cause notice or reasons recorded", "explanation": "Violates principles of natural justice and Article 14 protection against arbitrary state action.", "xp": 30}
                ]
            }
        ],
        "start_node": "intro",
        "nodes": {
            "intro": {
                "speaker": "Farhan Siddiqui",
                "dialogue": "My lawful community book kiosk was shut down overnight with zero notice or reason! How does the Constitution protect an ordinary citizen against arbitrary action?",
                "choices": [
                    {
                        "id": "c_m8_writ_path",
                        "text": "Identify violations of Natural Justice & Article 14/19, submit a written representation, and explore High Court Writ (Article 226) or Legal Aid.",
                        "trust_delta": 25,
                        "xp": 60,
                        "next_node": "outcome_constitution"
                    },
                    {
                        "id": "c_m8_nothing_can_be_done",
                        "text": "Assume citizens cannot challenge government orders.",
                        "trust_delta": -15,
                        "xp": 5,
                        "next_node": "branch_empower"
                    }
                ]
            },
            "branch_empower": {
                "speaker": "AI Justice Companion",
                "dialogue": "The Constitution of India explicitly empowers citizens to challenge arbitrary state action through Articles 14, 19, 21, and Writ jurisdiction under Articles 226 (High Court) and 32 (Supreme Court)!",
                "choices": [
                    {
                        "id": "c_m8_challenge",
                        "text": "File a representation citing lack of notice and explore Article 226 Writ remedies.",
                        "trust_delta": 20,
                        "xp": 40,
                        "next_node": "outcome_constitution"
                    }
                ]
            },
            "outcome_constitution": {
                "is_terminal": True,
                "outcome_type": "success",
                "speaker": "Mission Debrief",
                "dialogue": "By invoking Natural Justice and Article 14 against an unreasoned order, Farhan secured a fair hearing and restoration of the kiosk.",
                "learning_summary": "Articles 14, 19, and 21 protect citizens from arbitrary state action. Principles of Natural Justice require notice and a fair hearing; Articles 226 & 32 provide constitutional writ remedies.",
                "xp_bonus": 110
            }
        }
    }
}

SIMULATOR_SCENARIOS = [
    {
        "id": "sim_wage_notice",
        "title": "The Sudden Termination & Withheld Pay",
        "category": "Labour & Documentation",
        "situation": (
            "Fictional Case: Rohan worked for 14 months at a logistics startup. After asking for overtime pay, "
            "he received an email saying his services are terminated 'effective today' and his last month's salary "
            "of ₹32,000 is withheld until he signs an NDA."
        ),
        "rag_query": "employment termination unpaid salary wages contract notice",
        "recommended_mission_id": "m1_unpaid_salary",
        "rubric": [
            {"concept": "Evidence Preservation", "keywords": ["offer", "contract", "email", "salary", "bank", "attendance", "proof", "record"], "feedback": "Preserve the employment contract, termination email, and bank/attendance records."},
            {"concept": "Refuse Coercive Waiver", "keywords": ["sign", "waive", "nda", "pressure", "refuse", "without"], "feedback": "Do not sign coercive waivers for earned wages."},
            {"concept": "Written Demand / Notice", "keywords": ["written", "reply", "notice", "email", "demand"], "feedback": "Send a formal written demand placing facts on record."},
            {"concept": "Lawful Forum", "keywords": ["labour", "commissioner", "samadhan", "legal aid", "authority"], "feedback": "Escalate to the Labour Commissioner or Samadhan portal."}
        ]
    },
    {
        "id": "sim_cyber_upi",
        "title": "The Phishing Link & Frozen Refund",
        "category": "Cyber & Consumer Safety",
        "situation": (
            "Fictional Case: Savita clicked a fake 'KYC Update' SMS link and lost ₹18,500 via an unauthorized UPI "
            "transaction 40 minutes ago. She hasn't called anyone yet."
        ),
        "rag_query": "cyber fraud unauthorized transaction banking liability reporting",
        "recommended_mission_id": "m4_stolen_identity",
        "rubric": [
            {"concept": "Immediate 1930 / Portal", "keywords": ["1930", "cybercrime", "portal", "cyber", "immediately", "golden"], "feedback": "Call 1930 and report on cybercrime.gov.in immediately during the golden hour to freeze funds."},
            {"concept": "Bank Notification", "keywords": ["bank", "block", "freeze", "dispute", "branch", "nodal"], "feedback": "Notify the bank immediately to block credentials and log an unauthorized transaction dispute."},
            {"concept": "Preserve Digital Proof", "keywords": ["screenshot", "sms", "upi", "utr", "reference", "transaction"], "feedback": "Save the SMS, phishing URL, and UPI UTR reference number."}
        ]
    },
    {
        "id": "sim_legal_notice_reply",
        "title": "The Inflated Cheque / Dues Notice",
        "category": "Legal Documentation",
        "situation": (
            "Fictional Case: A local vendor sends a lawyer's notice to Deepak claiming ₹95,000 for 'unpaid goods' "
            "from 2024, giving 15 days to pay. Deepak actually returned the defective goods and has a signed delivery challan."
        ),
        "rag_query": "legal notice reply limitation sale of goods defective",
        "recommended_mission_id": "m3_legal_notice",
        "rubric": [
            {"concept": "Distinguish Notice vs Summons", "keywords": ["summons", "court", "notice", "demand", "order"], "feedback": "Recognize it is a party's legal notice, not a court summons."},
            {"concept": "15-Day Written Reply", "keywords": ["15", "reply", "written", "registered", "post", "deadline"], "feedback": "Send a documented written reply within the 15-day window."},
            {"concept": "Attach Counter-Proof", "keywords": ["challan", "return", "defective", "proof", "receipt", "evidence"], "feedback": "Reference and attach the signed return delivery challan."}
        ]
    }
]

DAILY_CHALLENGES = [
    {
        "id": "dc_notice_vs_summons",
        "question": "You receive a 'Legal Notice' from a private advocate by Registered Post. Which statement is legally accurate?",
        "options": [
            {"id": "a", "text": "You will be arrested immediately if you don't pay within 24 hours.", "correct": False},
            {"id": "b", "text": "It is a formal demand from the sender's lawyer, not a court summons; you should note the deadline and send a documented written reply.", "correct": True},
            {"id": "c", "text": "You should tear it up so it has no legal effect.", "correct": False}
        ],
        "explanation": "A legal notice is a formal pre-litigation communication, not a court order. Responding in writing with facts and evidence protects your record.",
        "xp": 35
    },
    {
        "id": "dc_cyber_1930",
        "question": "If an unauthorized UPI/bank transfer happens due to a scam, what is India's official national cybercrime helpline number?",
        "options": [
            {"id": "a", "text": "1930 (and cybercrime.gov.in)", "correct": True},
            {"id": "b", "text": "1001", "correct": False},
            {"id": "c", "text": "Wait 30 days before reporting", "correct": False}
        ],
        "explanation": "Reporting immediately on 1930 or cybercrime.gov.in helps banks trace and hold disputed funds during the golden hour.",
        "xp": 35
    },
    {
        "id": "dc_nalsa",
        "question": "Who provides free legal aid and Lok Adalat services to eligible citizens in India?",
        "options": [
            {"id": "a", "text": "Private collection agencies", "correct": False},
            {"id": "b", "text": "NALSA (National Legal Services Authority) and State/District Legal Services Authorities", "correct": True},
            {"id": "c", "text": "Only commercial banks", "correct": False}
        ],
        "explanation": "Under the Legal Services Authorities Act, NALSA, SLSAs, and DLSAs provide free legal aid to eligible citizens and organize Lok Adalats.",
        "xp": 35
    }
]

BEYOND_THE_GAME_PORTALS = [
    {
        "name": "NALSA (National Legal Services Authority)",
        "url": "https://nalsa.gov.in",
        "category": "Free Legal Aid",
        "helpline": "15100",
        "description": "Official body providing free legal representation, legal awareness, and Lok Adalat services to eligible citizens."
    },
    {
        "name": "National Cyber Crime Reporting Portal",
        "url": "https://cybercrime.gov.in",
        "category": "Cyber Safety",
        "helpline": "1930",
        "description": "Official Government of India portal to report cyber frauds, identity theft, and online harassment."
    },
    {
        "name": "National Consumer Helpline (NCH) & E-Daakhil",
        "url": "https://consumerhelpline.gov.in",
        "category": "Consumer Rights",
        "helpline": "1915",
        "description": "Official consumer grievance registration portal and online Consumer Commission filing (E-Daakhil)."
    },
    {
        "name": "Tele-Law (Dept. of Justice)",
        "url": "https://www.tele-law.in",
        "category": "Legal Advice",
        "helpline": "CSC / App",
        "description": "Connects citizens with panel lawyers for pre-litigation legal advice through Common Service Centres."
    },
    {
        "name": "India Code (Official Central Acts)",
        "url": "https://www.indiacode.nic.in",
        "category": "Verified Statutes",
        "helpline": "Public Portal",
        "description": "Official digital repository of updated Central & State Acts of India (including BNS, BNSS, BSA)."
    },
    {
        "name": "NCW / Women's Helpline & SHe-Box",
        "url": "https://shebox.wcd.gov.in",
        "category": "Workplace & Safety",
        "helpline": "181",
        "description": "Official workplace sexual harassment complaint portal (SHe-Box) and 24x7 Women's Helpline (181)."
    }
]
