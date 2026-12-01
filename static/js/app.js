/**
 * NYAYASETU PREMIUM — app.js
 * Integrated Frontend Logic
 */

// --- Global State ---
let currentLang = 'en';
let sosActive = false;
let isCourtroomListening = false;
let courtRecorder;
let courtAnalysisInterval;

// --- Translations ---
const T = {
    en: {
        hearme: "Hearme AI",
        "hearme-sub": "Immediate Legal Assistance",
        mic: "MICROPHONE ACTIVE",
        nyaya: "NyayaSetu",
        "nyaya-sub": "Governance & Legal Support",
        "nyaya-body": "Your trusted bridge to legal aid, documentation, and governance in your language.",
        explore: "Explore Features",
        workspace: "NyayaSetu Workspace",
        t1: "Legal Doc Simplifier",
        t1d: "Upload documents, get plain-language summaries, ask questions in any language.",
        t2: "Legal Roadmap",
        t2d: "Describe your situation and get a clear, step-by-step legal action plan.",
        t3: "Legal Assistant",
        t3d: "Ask any legal question — rights, court procedures, compliance — answered simply.",
        t4: "Courtroom Assistant",
        t4d: "Real-time argument strategy during hearings using your evidence and case history."
    },
    kn: {
        hearme: "ಹಿಯರ್ ಮಿ ಎಐ",
        "hearme-sub": "ತಕ್ಷಣದ ಕಾನೂನು ಸಹಾಯ",
        mic: "ಮೈಕ್ ಸಕ್ರಿಯ",
        nyaya: "ನ್ಯಾಯಸೇತು",
        "nyaya-sub": "ಆಡಳಿತ ಮತ್ತು ಕಾನೂನು ಬೆಂಬಲ",
        "nyaya-body": "ನಿಮ್ಮ ಭಾಷೆಯಲ್ಲಿ ಕಾನೂನು ಸಹಾಯ, ದಾಖಲಾತಿ ಮತ್ತು ಆಡಳಿತಕ್ಕೆ ವಿಶ್ವಾಸಾರ್ಹ ಸೇತು.",
        explore: "ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಅನ್ವೇಷಿಸಿ",
        workspace: "ನ್ಯಾಯಸೇತು ಕಾರ್ಯಕ್ಷೇತ್ರ",
        t1: "ಕಾನೂನು ದಾಖಲೆ ಸರಳೀಕರಣ",
        t1d: "ದಾಖಲೆಗಳನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಿ, ಸಾರಾಂಶ ಪಡೆಯಿರಿ, ನಿಮ್ಮ ಭಾಷೆಯಲ್ಲಿ ಪ್ರಶ್ನಿಸಿ.",
        t2: "ಕಾನೂನು ಮಾರ್ಗಸೂಚಿ",
        t2d: "ನಿಮ್ಮ ಪರಿಸ್ಥಿತಿ ವಿವರಿಸಿ, ಹಂತ-ಹಂತದ ಕಾನೂನು ಯೋಜನೆ ಪಡೆಯಿರಿ.",
        t3: "ಕಾನೂನು ಸಹಾಯಕ",
        t3d: "ಯಾವುದೇ ಕಾನೂನು ಪ್ರಶ್ನೆ ಕೇಳಿ — ಹಕ್ಕುಗಳು, ನ್ಯಾಯಾಲಯ, ಅನುಸರಣೆ.",
        t4: "ನ್ಯಾಯಾಲಯದ ಸಹಾಯಕ",
        t4d: "ನಿಮ್ಮ ಪುರಾವೆ ಮತ್ತು ಪ್ರಕರಣದ ಇತಿಹಾಸವನ್ನು ಬಳಸಿಕೊಂಡು ವಿಚಾರಣೆಯ ಸಮಯದಲ್ಲಿ ನೈಜ-ಸಮಯದ ವಾದದ ತಂತ್ರ."
    },
    hi: {
        hearme: "हायरमी एआई",
        "hearme-sub": "तत्काल कानूनी सहायता",
        mic: "माइक सक्रिय",
        nyaya: "न्यायसेतु",
        "nyaya-sub": "शासन और कानूनी समर्थन",
        "nyaya-body": "अपनी भाषा में कानूनी सहायता, दस्तावेज़ीकरण और शासन के लिए विश्वसनीय सेतु।",
        explore: "सुविधाओं का अन्वेषण करें",
        workspace: "न्यायसेतु कार्यक्षेत्र",
        t1: "कानूनी दस्तावेज़ सरलीकरण",
        t1d: "दस्तावेज़ अपलोड करें, सारांश प्राप्त करें, अपनी भाषा में प्रश्न पूछें।",
        t2: "कानूनी रोडमैप",
        t2d: "अपनी स्थिति बताएं, चरण-दर-चरण कानूनी योजना पाएं।",
        t3: "कानूनी सहायक",
        t3d: "कोई भी कानूनी प्रश्न पूछें — अधिकार, अदालत, अनुपालन।",
        t4: "अदालत सहायक",
        t4d: "आपके साक्ष्य और केस इतिहास का उपयोग करके सुनवाई के दौरान वास्तविक समय की तर्क रणनीति।"
    }
};

// --- Language Switcher ---
function changeLang() {
    currentLang = document.getElementById('langSel').value;
    const t = T[currentLang];

    document.getElementById('t-hearme').innerText = t.hearme;
    document.getElementById('t-hearme-sub').innerText = t['hearme-sub'];
    document.getElementById('t-mic').innerText = t.mic;
    document.getElementById('t-nyaya').innerText = t.nyaya;
    document.getElementById('t-nyaya-sub').innerText = t['nyaya-sub'];
    document.getElementById('t-nyaya-body').innerText = t['nyaya-body'];
    document.getElementById('t-explore').innerText = t.explore;
    document.getElementById('t-workspace').innerText = t.workspace;
    document.getElementById('t-tile1').innerText = t.t1;
    document.getElementById('t-tile1d').innerText = t.t1d;
    document.getElementById('t-tile2').innerText = t.t2;
    document.getElementById('t-tile2d').innerText = t.t2d;
    document.getElementById('t-tile3').innerText = t.t3;
    document.getElementById('t-tile3d').innerText = t.t3d;
    document.getElementById('t-tile4').innerText = t.t4;
    document.getElementById('t-tile4d').innerText = t.t4d;

    // Sync with backend
    fetch('/api/settings', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ language: currentLang })
    });
}

// --- Navigation ---
function enterDash() {
    if (!AUTHENTICATED) {
        window.location.href = '/login';
        return;
    }
    document.getElementById('home-view').classList.add('hidden');
    document.getElementById('dashboard-view').classList.remove('hidden');
}

function exitDash() {
    document.getElementById('dashboard-view').classList.add('hidden');
    document.getElementById('home-view').classList.remove('hidden');
    backToMenu();
}

function backToMenu() {
    ['doc-view', 'generic-view', 'rp-view'].forEach(id => {
        document.getElementById(id).classList.add('hidden');
    });
    document.getElementById('features-menu').classList.remove('hidden');
}

function openModule(m) {
    document.getElementById('features-menu').classList.add('hidden');

    if (m === 'doc') {
        document.getElementById('doc-view').classList.remove('hidden');
    } else if (m === 'roleplay') {
        document.getElementById('rp-view').classList.remove('hidden');
    } else {
        window.currentChatMode = m;
        document.getElementById('generic-view').classList.remove('hidden');
        const title = document.getElementById('chat-mode-title');
        const welcome = document.getElementById('gen-welcome');
        const hist = document.getElementById('gen-hist');
        hist.innerHTML = '';

        if (m === 'roadmap') {
            title.innerText = 'Interactive Legal Roadmap';
            welcome.innerText = 'I am your Roadmap AI. Describe your legal situation and I will generate a step-by-step strategy for you.';
        } else {
            title.innerText = 'General Legal Assistant';
            welcome.innerText = 'I am your Legal Assistant. Ask me anything about your rights, court procedures, or legal compliance.';
        }
        hist.appendChild(welcome);
    }
}

// --- SOS Logic ---
function toggleSOS() {
    sosActive = !sosActive;
    const ring = document.getElementById('sos-ring');
    const label = document.getElementById('sos-label');
    const badge = document.getElementById('sos-badge');
    const nyayaCard = document.getElementById('nyaya-card');
    const chatCard = document.getElementById('sos-chat-card');

    if (sosActive) {
        ring.classList.add('active');
        label.innerText = 'STOP';
        badge.classList.remove('hidden');
        nyayaCard.classList.add('hidden');
        chatCard.classList.remove('hidden');
        startPanicRecording();
    } else {
        ring.classList.remove('active');
        label.innerText = 'SOS';
        badge.classList.add('hidden');
        // We no longer automatically hide the chatCard here to allow review
        stopPanicRecording();
    }
}

function dismissSOS() {
    sosActive = false;
    stopPanicRecording();
    document.getElementById('sos-chat-card').classList.add('hidden');
    document.getElementById('nyaya-card').classList.remove('hidden');
    const ring = document.getElementById('sos-ring');
    const label = document.getElementById('sos-label');
    const badge = document.getElementById('sos-badge');
    ring.classList.remove('active');
    label.innerText = 'SOS';
    badge.classList.add('hidden');
}

async function showPanicHistory() {
    const modal = document.getElementById('panic-history-modal');
    const list = document.getElementById('panic-history-list');
    modal.classList.remove('hidden');
    list.innerHTML = '<div class="loading">Fetching history...</div>';

    try {
        const resp = await fetch('/api/panic/history');
        const items = await resp.json();
        list.innerHTML = '';
        
        if (items.length === 0) {
            list.innerHTML = '<p style="text-align:center; color:var(--muted)">No previous records found.</p>';
            return;
        }

        items.forEach(item => {
            const el = document.createElement('div');
            el.className = 'history-item';
            el.innerHTML = `
                <div class="hist-hdr">
                    <span class="hist-time">📅 ${item.timestamp}</span>
                </div>
                <div class="hist-body">
                    <p><b>User:</b> ${item.transcript}</p>
                    <p><b>AI:</b> ${item.response}</p>
                </div>
                <div class="rule" style="margin:10px 0"></div>
            `;
            list.appendChild(el);
        });
    } catch (err) {
        list.innerHTML = '<p class="error">Failed to load history.</p>';
    }
}

function closePanicHistory() {
    document.getElementById('panic-history-modal').classList.add('hidden');
}

// --- Panic / SOS Engine ---
let panicInterval;
let panicRecorder;
let panicChunks = [];

async function startPanicRecording() {
    addSOSBubble('ai', 'Hearme AI is active. I am listening. Please describe your situation clearly.');
    const cycle = async () => {
        if (!sosActive) return;
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        panicRecorder = new MediaRecorder(stream);
        panicChunks = [];
        panicRecorder.ondataavailable = e => panicChunks.push(e.data);
        panicRecorder.onstop = async () => {
            const blob = new Blob(panicChunks, { type: 'audio/wav' });
            processPanicChunk(blob);
        };
        panicRecorder.start();
        setTimeout(() => { if (panicRecorder && panicRecorder.state === 'recording') panicRecorder.stop(); }, 10000);
    };
    cycle();
    panicInterval = setInterval(cycle, 12000);
}

function stopPanicRecording() {
    clearInterval(panicInterval);
    if (panicRecorder && panicRecorder.state === 'recording') panicRecorder.stop();
}

async function processPanicChunk(blob) {
    const fd = new FormData();
    fd.append('audio', blob);
    fd.append('language', currentLang);

    const tResp = await fetch('/api/transcribe', { method: 'POST', body: fd });
    const tData = await tResp.json();

    if (tData.status === 'success' && tData.text.trim()) {
        addSOSBubble('user', tData.text);
        
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: tData.text, feature: 'panic_mode', language: currentLang })
        });

        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        let bubble = createSOSBubble('ai');
        let fullText = '';
        while (true) {
            const { value, done } = await reader.read();
            if (done) break;
            const chunk = decoder.decode(value);
            const lines = chunk.split('\n');
            for (const line of lines) {
                if (line.startsWith('data: ')) {
                    const data = line.slice(6);
                    if (data === '[DONE]') break;
                    fullText += data;
                    bubble.innerText = fullText;
                    document.getElementById('sos-hist').scrollTop = document.getElementById('sos-hist').scrollHeight;
                }
            }
        }
        speakResponse(fullText);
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

function createSOSBubble(who) {
    const h = document.getElementById('sos-hist');
    const b = document.createElement('div');
    b.className = 'bubble ' + who;
    h.appendChild(b);
    return b;
}

// --- Courtroom Assistant Logic ---
async function toggleCourtRecording() {
    const btn = document.getElementById('courtStartBtn');
    if (isCourtroomListening) {
        stopCourtroomListening();
        btn.innerText = "Start Real-time Analysis";
        btn.style.borderColor = "var(--crimson)";
        btn.style.color = "var(--crimson)";
    } else {
        // Clear previous session data ONLY when starting fresh
        const defBox = document.getElementById('def-txt');
        const oppBox = document.getElementById('opp-txt');
        defBox.innerHTML = '<div class="session-start">--- New Session Started ---</div>';
        oppBox.innerHTML = '<div class="session-start">--- New Session Started ---</div>';
        
        await startCourtroomListening();
        btn.innerText = "Stop / Pause Analysis";
        btn.style.borderColor = "var(--gold)";
        btn.style.color = "var(--gold)";
    }
}

async function startCourtroomListening() {
    isCourtroomListening = true;
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    courtRecorder = new MediaRecorder(stream);
    courtRecorder.ondataavailable = e => {
        if (e.data.size > 0) analyzeCourtChunk(e.data);
    };
    courtAnalysisInterval = setInterval(() => {
        if (courtRecorder.state === 'recording') {
            courtRecorder.stop();
            courtRecorder.start();
        }
    }, 8000);
    courtRecorder.start();
}

function stopCourtroomListening() {
    isCourtroomListening = false;
    if (courtRecorder) courtRecorder.stop();
    clearInterval(courtAnalysisInterval);
}

async function analyzeCourtChunk(blob) {
    const formData = new FormData();
    formData.append('audio', blob, 'chunk.wav');
    formData.append('language', currentLang);
    
    try {
        const response = await fetch('/api/courtroom/analyze', { method: 'POST', body: formData });
        if (response.status === 200) {
            const reader = response.body.getReader();
            const decoder = new TextDecoder();
            const argBox = document.getElementById('def-txt');
            const oppBox = document.getElementById('opp-txt'); // Transcription
            
            let fullChunkAI = '';
            let currentStrategyBubble = null;
            
            while (true) {
                const { value, done } = await reader.read();
                if (done) break;
                const chunk = decoder.decode(value);
                const lines = chunk.split('\n');
                
                for (const line of lines) {
                    if (line.startsWith('data: ')) {
                        const content = line.slice(6);
                        
                        // Handle Transcription
                        if (content.startsWith('TRANSCRIPT: ')) {
                            const transcriptText = content.replace('TRANSCRIPT: ', '');
                            // Remove placeholder if exists
                            if (oppBox.innerText.includes('Awaiting')) oppBox.innerHTML = '';
                            
                            oppBox.innerHTML += `<div class="transcript-line">• ${transcriptText} <span class="live-tag">[Live]</span></div>`;
                            oppBox.scrollTop = oppBox.scrollHeight;
                            continue;
                        }

                        if (content === '[DONE]') {
                            if (document.getElementById('ttsToggle').checked) speakResponse(fullChunkAI);
                            break;
                        }

                        // Handle AI Strategy Chunks
                        fullChunkAI += content;
                        
                        // Remove placeholder if exists
                        if (argBox.innerText.includes('Analyzing')) argBox.innerHTML = '';

                        // Create a new strategy block for this specific 8-second window
                        if (!currentStrategyBubble) {
                            currentStrategyBubble = document.createElement('div');
                            currentStrategyBubble.className = 'strategy-block';
                            argBox.appendChild(currentStrategyBubble);
                        }
                        
                        currentStrategyBubble.innerHTML = formatMessageText(fullChunkAI);
                        argBox.scrollTop = argBox.scrollHeight;
                    }
                }
            }
        }
    } catch (err) { console.error("Analysis Error:", err); }
}

// --- Legal Doc Simplifier Logic ---
async function autoSimplifyDoc(e) {
    const file = e.target.files[0];
    if (!file) return;

    const formData = new FormData();
    formData.append('document', file);
    formData.append('language', currentLang);

    const btn = document.querySelector('#doc-view .up-btn');
    const summaryArea = document.getElementById('summary-area');
    const summaryTxt = document.getElementById('summary-txt');
    
    btn.innerText = '⌛ Simplifying...';
    btn.disabled = true;

    try {
        const response = await fetch('/api/simplify-document', { method: 'POST', body: formData });
        const data = await response.json();
        
        if (data.status === 'success') {
            btn.innerText = '✅ Simplified';
            summaryArea.classList.remove('hidden');
            summaryTxt.innerHTML = formatMessageText(data.response);
            addRAGBubble('ai', `I've simplified "${data.doc_name}". You can now ask me any questions about its contents.`);
        } else {
            alert(data.message);
            btn.innerText = 'Select Document';
        }
    } catch (err) {
        btn.innerText = 'Error';
        console.error(err);
    } finally {
        btn.disabled = false;
    }
}

async function sendRAG() {
    const inp = document.getElementById('rag-inp');
    const txt = inp.value.trim();
    if (!txt) return;
    inp.value = '';
    addRAGBubble('user', txt);

    const response = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
            message: txt, 
            feature: 'document_discovery', 
            language: currentLang,
            is_doc_chat: true 
        })
    });

    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let bubble = createRAGBubble('ai');
    let fullText = '';
    while (true) {
        const { value, done } = await reader.read();
        if (done) break;
        const chunk = decoder.decode(value);
        const lines = chunk.split('\n');
        for (const line of lines) {
            if (line.startsWith('data: ')) {
                const data = line.slice(6);
                if (data === '[DONE]') break;
                fullText += data;
                bubble.innerHTML = formatMessageText(fullText);
                document.getElementById('rag-hist').scrollTop = document.getElementById('rag-hist').scrollHeight;
            }
        }
    }
}

function addRAGBubble(who, msg) {
    const h = document.getElementById('rag-hist');
    const b = document.createElement('div');
    b.className = 'bubble ' + who;
    b.innerHTML = formatMessageText(msg);
    h.appendChild(b);
    h.scrollTop = h.scrollHeight;
}

function createRAGBubble(who) {
    const h = document.getElementById('rag-hist');
    const b = document.createElement('div');
    b.className = 'bubble ' + who;
    h.appendChild(b);
    return b;
}

async function handleFileSelect(e) {
    const files = e.target.files;
    if (files.length === 0) return;
    
    const party = prompt("Which party are we representing? (e.g., Petitioner, Defendant, Appellant)");
    if (!party) return;

    const formData = new FormData();
    for (let file of files) formData.append('documents', file);
    formData.append('party', party);
    
    const btn = document.querySelector('#rp-view .up-btn');
    if (!btn) return;
    btn.innerText = '⏳ Ingesting...';
    btn.disabled = true;

    try {
        const response = await fetch('/api/courtroom/upload', { method: 'POST', body: formData });
        const result = await response.json();
        if (result.status === 'success') {
            btn.innerText = '✅ Evidence Ready';
        }
    } catch (err) { btn.innerText = "Upload Failed"; }
}

// --- General Chat Helpers ---
function formatMessageText(text) {
    if (!text) return '';
    // Standardize bold
    let formatted = text.replace(/\*\*(.*?)\*\*/g, '<b>$1</b>');
    // Ensure bullets are on new lines and have a gap
    formatted = formatted.replace(/•/g, '<br>•');
    // Handle numbered lists too
    formatted = formatted.replace(/(\d\.)/g, '<br>$1');
    // Remove triple+ br
    formatted = formatted.replace(/(<br>){3,}/g, '<br><br>');
    return formatted.trim();
}

async function sendGen() {
    const inp = document.getElementById('gen-inp');
    const txt = inp.value.trim();
    if (!txt) return;
    inp.value = '';
    addGenBubble('user', txt);

    const response = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: txt, feature: window.currentChatMode, language: currentLang })
    });

    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let bubble = createGenBubble('ai');
    let fullText = '';
    while (true) {
        const { value, done } = await reader.read();
        if (done) break;
        const chunk = decoder.decode(value);
        const lines = chunk.split('\n');
        for (const line of lines) {
            if (line.startsWith('data: ')) {
                const data = line.slice(6);
                if (data === '[DONE]') break;
                fullText += data;
                bubble.innerHTML = formatMessageText(fullText);
                document.getElementById('gen-hist').scrollTop = document.getElementById('gen-hist').scrollHeight;
            }
        }
    }
}

function addGenBubble(who, msg) {
    const h = document.getElementById('gen-hist');
    const b = document.createElement('div');
    b.className = 'bubble ' + who;
    b.innerHTML = formatMessageText(msg);
    h.appendChild(b);
    h.scrollTop = h.scrollHeight;
}

function createGenBubble(who) {
    const h = document.getElementById('gen-hist');
    const b = document.createElement('div');
    b.className = 'bubble ' + who;
    h.appendChild(b);
    return b;
}

async function speakResponse(text) {
    const resp = await fetch('/api/synthesize', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text: text, language: currentLang })
    });
    const data = await resp.json();
    if (data.status === 'success') {
        const audio = new Audio(data.audio_url);
        audio.play();
    }
}

function logoutUser() {
    fetch('/api/auth/logout').then(() => window.location.reload());
}

window.onload = () => {
    // Initial translations
    changeLang();
};

// --- Speech to Text (STT) Logic ---
let recognition;
function toggleMic(inputId) {
    const btn = event.currentTarget;
    const input = document.getElementById(inputId);

    if (btn.classList.contains('recording')) {
        recognition.stop();
        btn.classList.remove('recording');
        return;
    }

    if (!('webkitSpeechRecognition' in window)) {
        alert("Speech Recognition not supported in this browser.");
        return;
    }

    recognition = new webkitSpeechRecognition();
    recognition.continuous = false;
    recognition.interimResults = false;
    recognition.lang = currentLang === 'hi' ? 'hi-IN' : (currentLang === 'kn' ? 'kn-IN' : 'en-IN');

    recognition.onstart = () => {
        btn.classList.add('recording');
    };

    recognition.onresult = (event) => {
        const transcript = event.results[0][0].transcript;
        input.value = transcript;
        btn.classList.remove('recording');
        // Auto-send if it's the main chat
        if(inputId === 'gen-inp') sendGen();
        else if(inputId === 'rag-inp') sendRAG();
    };

    recognition.onerror = () => {
        btn.classList.remove('recording');
    };

    recognition.onend = () => {
        btn.classList.remove('recording');
    };

    recognition.start();
}
