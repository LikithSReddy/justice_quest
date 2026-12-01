// =============================================
//   NYAYASETU — script.js
// =============================================

// --------------------------------------------
// TRANSLATIONS
// --------------------------------------------
const T = {
    en: {
        hearme:      "Hearme AI",
        "hearme-sub":"Immediate Legal Assistance",
        mic:         "MICROPHONE ACTIVE",
        nyaya:       "NyayaSetu",
        "nyaya-sub": "Governance & Legal Support",
        "nyaya-body":"Your trusted bridge to legal aid, documentation, and governance in your language.",
        explore:     "Explore Features",
        workspace:   "NyayaSetu Workspace",
        t1:  "Legal Doc Simplifier",
        t1d: "Upload documents, get plain-language summaries, ask questions in any language.",
        t2:  "Legal Roadmap",
        t2d: "Describe your situation and get a clear, step-by-step legal action plan.",
        t3:  "Legal Assistant",
        t3d: "Ask any legal question — rights, court procedures, compliance — answered simply.",
        t4:  "Court Roleplay",
        t4d: "Simulate courtroom arguments with AI opposing counsel and auto-generated defence strategy."
    },
    kn: {
        hearme:      "ಹಿಯರ್ ಮಿ ಎಐ",
        "hearme-sub":"ತಕ್ಷಣದ ಕಾನೂನು ಸಹಾಯ",
        mic:         "ಮೈಕ್ ಸಕ್ರಿಯ",
        nyaya:       "ನ್ಯಾಯಸೇತು",
        "nyaya-sub": "ಆಡಳಿತ ಮತ್ತು ಕಾನೂನು ಬೆಂಬಲ",
        "nyaya-body":"ನಿಮ್ಮ ಭಾಷೆಯಲ್ಲಿ ಕಾನೂನು ಸಹಾಯ, ದಾಖಲಾತಿ ಮತ್ತು ಆಡಳಿತಕ್ಕೆ ವಿಶ್ವಾಸಾರ್ಹ ಸೇತು.",
        explore:     "ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಅನ್ವೇಷಿಸಿ",
        workspace:   "ನ್ಯಾಯಸೇತು ಕಾರ್ಯಕ್ಷೇತ್ರ",
        t1:  "ಕಾನೂನು ದಾಖಲೆ ಸರಳೀಕರಣ",
        t1d: "ದಾಖಲೆಗಳನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಿ, ಸಾರಾಂಶ ಪಡೆಯಿರಿ, ನಿಮ್ಮ ಭಾಷೆಯಲ್ಲಿ ಪ್ರಶ್ನಿಸಿ.",
        t2:  "ಕಾನೂನು ಮಾರ್ಗಸೂಚಿ",
        t2d: "ನಿಮ್ಮ ಪರಿಸ್ಥಿತಿ ವಿವರಿಸಿ, ಹಂತ-ಹಂತದ ಕಾನೂನು ಯೋಜನೆ ಪಡೆಯಿರಿ.",
        t3:  "ಕಾನೂನು ಸಹಾಯಕ",
        t3d: "ಯಾವುದೇ ಕಾನೂನು ಪ್ರಶ್ನೆ ಕೇಳಿ — ಹಕ್ಕುಗಳು, ನ್ಯಾಯಾಲಯ, ಅನುಸರಣೆ.",
        t4:  "ನ್ಯಾಯಾಲಯ ಪಾತ್ರಾಭಿನಯ",
        t4d: "AI ವಿರೋಧಿ ವಕೀಲರೊಂದಿಗೆ ನ್ಯಾಯಾಲಯ ಸಿಮ್ಯುಲೇಶನ್."
    },
    hi: {
        hearme:      "हायरमी एआई",
        "hearme-sub":"तत्काल कानूनी सहायता",
        mic:         "माइक सक्रिय",
        nyaya:       "न्यायसेतु",
        "nyaya-sub": "शासन और कानूनी समर्थन",
        "nyaya-body":"अपनी भाषा में कानूनी सहायता, दस्तावेज़ीकरण और शासन के लिए विश्वसनीय सेतु।",
        explore:     "सुविधाओं का अन्वेषण करें",
        workspace:   "न्यायसेतु कार्यक्षेत्र",
        t1:  "कानूनी दस्तावेज़ सरलीकरण",
        t1d: "दस्तावेज़ अपलोड करें, सारांश प्राप्त करें, अपनी भाषा में प्रश्न पूछें।",
        t2:  "कानूनी रोडमैप",
        t2d: "अपनी स्थिति बताएं, चरण-दर-चरण कानूनी योजना पाएं।",
        t3:  "कानूनी सहायक",
        t3d: "कोई भी कानूनी प्रश्न पूछें — अधिकार, अदालत, अनुपालन।",
        t4:  "अदालत रोलप्ले",
        t4d: "AI विरोधी वकील के साथ अदालत का अनुकरण करें।"
    }
};

// --------------------------------------------
// STATE
// --------------------------------------------
let lang        = 'en';
let sosActive   = false;
let docUploaded = false;
let chatMode    = 'assistant';

// --------------------------------------------
// LANGUAGE SWITCHER
// --------------------------------------------
function changeLang() {
    lang = document.getElementById('langSel').value;
    const t = T[lang];

    document.getElementById('t-hearme').innerText      = t.hearme;
    document.getElementById('t-hearme-sub').innerText  = t['hearme-sub'];
    document.getElementById('t-mic').innerText         = t.mic;
    document.getElementById('t-nyaya').innerText       = t.nyaya;
    document.getElementById('t-nyaya-sub').innerText   = t['nyaya-sub'];
    document.getElementById('t-nyaya-body').innerText  = t['nyaya-body'];
    document.getElementById('t-explore').innerText     = t.explore;
    document.getElementById('t-workspace').innerText   = t.workspace;
    document.getElementById('t-tile1').innerText       = t.t1;
    document.getElementById('t-tile1d').innerText      = t.t1d;
    document.getElementById('t-tile2').innerText       = t.t2;
    document.getElementById('t-tile2d').innerText      = t.t2d;
    document.getElementById('t-tile3').innerText       = t.t3;
    document.getElementById('t-tile3d').innerText      = t.t3d;
    document.getElementById('t-tile4').innerText       = t.t4;
    document.getElementById('t-tile4d').innerText      = t.t4d;
}

// --------------------------------------------
// SOS TOGGLE
// --------------------------------------------
function toggleSOS() {
    sosActive = !sosActive;

    const ring     = document.getElementById('sos-ring');
    const label    = document.getElementById('sos-label');
    const badge    = document.getElementById('sos-badge');
    const nyayaCard = document.getElementById('nyaya-card');
    const chatCard  = document.getElementById('sos-chat-card');

    if (sosActive) {
        ring.classList.add('active');
        label.innerText = 'STOP';
        badge.classList.remove('hidden');
        nyayaCard.classList.add('hidden');
        chatCard.classList.remove('hidden');

        // Simulate incoming live conversation
        setTimeout(() => addSOSBubble('ai', 'Hearme AI is active. I am listening. Please describe your situation clearly.'), 800);
        setTimeout(() => addSOSBubble('user', 'I need help. My landlord is forcing me out without any notice.'), 2200);
        setTimeout(() => addSOSBubble('ai', 'Understood. Under the Rent Control Act, eviction without a 30-day written notice is illegal. Do not vacate. I am connecting you with a legal aid officer now.'), 3800);

    } else {
        ring.classList.remove('active');
        label.innerText = 'SOS';
        badge.classList.add('hidden');
        nyayaCard.classList.remove('hidden');
        chatCard.classList.add('hidden');
        // Clear SOS chat history on stop
        document.getElementById('sos-hist').innerHTML =
            '<div class="bubble ai">Hearme AI is active. Speak clearly. Everything is private and secure.</div>';
    }
}

function addSOSBubble(who, msg) {
    const h = document.getElementById('sos-hist');
    const b = document.createElement('div');
    b.className = 'bubble ' + who;
    b.innerText = msg;
    h.appendChild(b);
    h.scrollTop = h.scrollHeight;
}

// --------------------------------------------
// DASHBOARD NAVIGATION
// --------------------------------------------
function enterDash() {
    document.getElementById('home-view').classList.add('hidden');
    document.getElementById('dashboard-view').classList.remove('hidden');
}

function exitDash() {
    document.getElementById('dashboard-view').classList.add('hidden');
    document.getElementById('home-view').classList.remove('hidden');
    backToMenu(); // reset inner views
}

function backToMenu() {
    ['doc-view', 'generic-view', 'rp-view'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.classList.add('hidden');
    });
    document.getElementById('features-menu').classList.remove('hidden');
}

function openModule(m) {
    document.getElementById('features-menu').classList.add('hidden');

    if (m === 'doc') {
        document.getElementById('doc-view').classList.remove('hidden');

    } else if (m === 'roleplay') {
        // Reset roleplay state
        document.getElementById('rp-setup').classList.remove('hidden');
        document.getElementById('rp-active').classList.add('hidden');
        const startBtn = document.getElementById('rp-start-btn');
        startBtn.style.opacity = '0.4';
        startBtn.style.pointerEvents = 'none';
        const attachBtn = document.getElementById('rp-attach-btn');
        if (attachBtn) { attachBtn.innerText = 'Attach Case Files'; attachBtn.disabled = false; }
        document.getElementById('opp-txt').innerText = 'Awaiting proceeding...';
        document.getElementById('def-txt').innerText = 'Scanning opposing arguments...';
        document.getElementById('rp-view').classList.remove('hidden');

    } else {
        chatMode = m;
        document.getElementById('generic-view').classList.remove('hidden');

        const histEl    = document.getElementById('gen-hist');
        const welcomeEl = document.getElementById('gen-welcome');
        histEl.innerHTML = '';

        if (m === 'roadmap') {
            document.getElementById('chat-mode-title').innerText = 'Interactive Legal Roadmap';
            welcomeEl.innerText = 'I am your Roadmap AI. Describe your legal situation and I will generate a step-by-step strategy for you.';
        } else {
            document.getElementById('chat-mode-title').innerText = 'General Legal Assistant';
            welcomeEl.innerText = 'I am your Legal Assistant. Ask me anything about your rights, court procedures, or legal compliance.';
        }
        histEl.appendChild(welcomeEl);
    }
}

// --------------------------------------------
// DOC SIMPLIFIER — UPLOAD SIMULATION
// --------------------------------------------
function simUpload() {
    const btn = document.querySelector('#upload-zone .up-btn');
    btn.innerText = '⏳ Analysing...';
    btn.disabled = true;

    setTimeout(() => {
        docUploaded = true;
        document.getElementById('upload-zone').classList.add('hidden');
        document.getElementById('summary-area').classList.remove('hidden');
        document.getElementById('rag-controls').classList.remove('hidden');

        const summaryText =
            'File: LeaseAgreement_V2.pdf\n\n' +
            '1. Tenant must give 30-day notice before vacating.\n' +
            '2. Liability capped at ₹50,000 per incident.\n' +
            '3. Auto-renewal applies unless terminated in writing.\n' +
            '4. Landlord cannot enter premises without 24-hr prior notice.';

        typeWriter(
            document.getElementById('summary-txt'),
            summaryText,
            () => addRAGBubble('ai', 'Document ingested. Ask me anything about this lease agreement — in any language.')
        );
    }, 1800);
}

// --------------------------------------------
// RAG CHAT
// --------------------------------------------
function addRAGBubble(who, msg) {
    const h = document.getElementById('rag-hist');
    const b = document.createElement('div');
    b.className = 'bubble ' + who;
    b.innerText = msg;
    h.appendChild(b);
    h.scrollTop = h.scrollHeight;
}

function sendRAG() {
    const inp = document.getElementById('rag-inp');
    const txt = inp.value.trim();
    if (!txt) return;
    inp.value = '';
    addRAGBubble('user', txt);

    setTimeout(() => {
        const l = txt.toLowerCase();
        let r = 'Based on the document, I found no specific clause matching your query. Please consult your advocate for further clarity.';

        if (!docUploaded) {
            r = 'Please upload a legal document first so I can analyse its contents and answer your question.';
        } else if (l.includes('notice') || l.includes('evict')) {
            r = 'Section 2 of your lease requires a 30-day written notice before any eviction proceedings. Any notice not delivered by registered post is legally invalid.';
        } else if (l.includes('liab') || l.includes('damage')) {
            r = 'Clause 4 limits liability to ₹50,000 per incident. Property damage claims must be submitted in writing within 48 hours of the event.';
        } else if (l.includes('renew') || l.includes('auto')) {
            r = 'Clause 6 enforces automatic renewal unless written termination is submitted at least 60 days before the expiry of the current term.';
        }

        addRAGBubble('ai', r);
    }, 1200);
}

// --------------------------------------------
// GENERIC CHAT (Roadmap & Assistant)
// --------------------------------------------
function addGenBubble(who, msg) {
    const h = document.getElementById('gen-hist');
    const b = document.createElement('div');
    b.className = 'bubble ' + who;
    b.innerHTML = msg.replace(/\n/g, '<br>');
    h.appendChild(b);
    h.scrollTop = h.scrollHeight;
}

function sendGen() {
    const inp = document.getElementById('gen-inp');
    const txt = inp.value.trim();
    if (!txt) return;
    inp.value = '';
    addGenBubble('user', txt);

    setTimeout(() => {
        const l = txt.toLowerCase();
        let r = '';

        if (chatMode === 'roadmap') {
            if (l.includes('divorce') || l.includes('separation')) {
                r = 'Roadmap Generated:\n① Gather financial records & property documents\n② File separation petition at Family Court\n③ Await 30-day mandatory mediation period\n④ If unresolved, proceed to contested hearing\n\nShall I help draft the initial petition?';
            } else if (l.includes('evict') || l.includes('tenant')) {
                r = 'Roadmap Generated:\n① Issue formal 30-day notice via registered post\n② File Unlawful Detainer suit if tenant remains\n③ Attend eviction hearing (typically 2–4 weeks)\n④ Obtain court order for possession\n\nWant standard notice templates?';
            } else {
                r = 'Roadmap Generated:\n① Collect all evidence & correspondence\n② File formal complaint or claim\n③ Await standard mediation window\n④ Proceed to tribunal if unresolved\n\nShare more details so I can tailor this roadmap.';
            }
        } else {
            if (l.includes('fee') || l.includes('cost')) {
                r = 'Initial court filings typically range from ₹500 to ₹5,000 depending on jurisdiction and case type. Free legal aid is available under the NALSA scheme for eligible citizens.';
            } else if (l.includes('right') || l.includes('arrest')) {
                r = 'Under Article 22 of the Indian Constitution, every person has the right to be informed of the grounds of arrest, to consult a lawyer, and must be produced before a magistrate within 24 hours.';
            } else {
                r = 'Under applicable legal frameworks, your constitutional rights guarantee protection before a formal tribunal. Document all evidence securely and maintain a written record of all communications.';
            }
        }

        addGenBubble('ai', r);
    }, 1000);
}

// --------------------------------------------
// COURT ROLEPLAY
// --------------------------------------------
function simRPUpload() {
    const btn = document.getElementById('rp-attach-btn');
    btn.innerText = '⏳ Ingesting files...';
    btn.disabled = true;

    setTimeout(() => {
        btn.innerText = '✅ Files Attached';
        const startBtn = document.getElementById('rp-start-btn');
        startBtn.style.opacity = '1';
        startBtn.style.pointerEvents = 'auto';
    }, 1500);
}

function startRP() {
    document.getElementById('rp-setup').classList.add('hidden');
    document.getElementById('rp-active').classList.remove('hidden');

    const oppStr =
        'Your Honour, the tenant wilfully ignored the 30-day notice stipulated under Section 4 of the lease agreement. ' +
        'Their continued occupation constitutes illegal detainer, causing my client severe financial distress and loss of rental income.\n\n' +
        'We respectfully request immediate eviction and full compensation for all ensuing delays, amounting to ₹1,20,000.';

    const defStr =
        'DEFENCE STRATEGY GENERATED:\n\n' +
        '① PROCEDURAL DEFECT — The notice was not delivered via registered post as strictly required by Clause 4.2. It is legally void.\n\n' +
        '② FINANCIAL DISTRESS — Demand opposing counsel prove actual loss: rent was held securely in standard escrow throughout the period.\n\n' +
        '③ HABITABILITY — File a counter-motion: the landlord failed to maintain livable conditions for over 6 months, violating the implied Warranty of Habitability.\n\n' +
        '④ DELAY GROUNDS — Request a stay of eviction citing the landlord\'s documented failure to respond to written maintenance requests.';

    const opp = document.getElementById('opp-txt');
    const def = document.getElementById('def-txt');
    opp.innerText = '';
    def.innerText = '';

    typeWriter(opp, oppStr, () => {
        setTimeout(() => typeWriter(def, defStr), 400);
    });
}

// --------------------------------------------
// UTILITY: TYPEWRITER EFFECT
// --------------------------------------------
function typeWriter(el, str, cb, i = 0) {
    if (i < str.length) {
        el.innerText += str.charAt(i);
        setTimeout(() => typeWriter(el, str, cb, i + 1), 14);
    } else if (cb) {
        cb();
    }
}

// --------------------------------------------
// SPEECH SYNTHESIS (TTS) — optional
// --------------------------------------------
function speakOutLoud(text) {
    if ('speechSynthesis' in window) {
        window.speechSynthesis.cancel();
        const utterance = new SpeechSynthesisUtterance(text);
        const voices = window.speechSynthesis.getVoices();
        const preferred = voices.find(v => v.lang.includes('en') && v.name.includes('Google'));
        if (preferred) utterance.voice = preferred;
        utterance.rate = 1.0;
        window.speechSynthesis.speak(utterance);
    }
}
