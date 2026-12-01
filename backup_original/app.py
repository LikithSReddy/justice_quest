import os
import uuid
import random
from flask import Flask, request, jsonify, render_template, redirect, url_for, session, Response, stream_with_context
from flask_cors import CORS
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from database import db, init_db, User, Case, TimelineEvent, LegalMemory, Setting, PanicRecord
from services.llm_service import LLMService
from services.audio_service import AudioService
from services.rag_service import RAGService
from dotenv import load_dotenv
import io
from pypdf import PdfReader
import concurrent.futures

load_dotenv()

app = Flask(__name__, template_folder="templates", static_folder="static")
app.secret_key = os.getenv("FLASK_SECRET_KEY", "nyayasetu_secret_v3")
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv("DATABASE_URL", "sqlite:///nyayasetu.db")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

print("[*] Initializing Legal Database...")
init_db(app)

# --- Auth Setup ---
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login_page'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

print("[*] Loading AI Services (Large models may take a minute)...")
llm_service = LLMService()
audio_service = AudioService()
rag_service = RAGService()
print("[*] All Services Ready. Starting Server...")

# --- Page Routes ---
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login')
def login_page():
    return render_template('login.html')

@app.route('/dashboard')
@login_required
def dashboard_redirect():
    return redirect(url_for('home'))

# --- Auth API ---
@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.json
    email = data.get('email', '').strip()
    password = data.get('password')
    
    print(f"DEBUG: Registration attempt for email: [{email}]")
    
    if not email:
        return jsonify({"status": "error", "message": "Email is required"}), 400

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        print(f"DEBUG: Registration failed - Email [{email}] already exists in DB.")
        return jsonify({"status": "error", "message": "Email already exists"}), 400
    
    try:
        new_user = User(email=email)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()
        print(f"DEBUG: Successfully created user: {email}")
    except Exception as e:
        db.session.rollback()
        print(f"DEBUG: Database error during registration: {str(e)}")
        return jsonify({"status": "error", "message": "Database error occurred"}), 500
    
    # Initialize settings for user
    if not new_user.settings:
        new_user.settings = Setting(user_id=new_user.id)
    db.session.commit()
    
    login_user(new_user)
    return jsonify({"status": "success", "message": "Account created and logged in"})

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    
    user = User.query.filter_by(email=email).first()
    if user and user.check_password(password):
        login_user(user)
        return jsonify({"status": "success", "message": "Login successful"})
    return jsonify({"status": "error", "message": "Invalid credentials"}), 401

@app.route('/api/auth/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login_page'))

# --- AI & Other APIs (Protected) ---
@app.route('/api/chat', methods=['POST'])
@login_required
def chat():
    data = request.json
    user_input = data.get('message')
    feature = data.get('feature', 'default')
    language = data.get('language', 'en')

    # Get legal context if needed
    context = rag_service.search_legal_context(user_input)
    
    # Check for document context in session
    doc_context = session.get('doc_context', '')
    is_doc_chat = data.get('is_doc_chat', False)
    
    if is_doc_chat and doc_context:
        context += f"\n\nCONTEXT FROM UPLOADED DOCUMENT:\n{doc_context}"
    
    # Construct prompts based on feature
    system_prompt = llm_service.get_prompt_for_feature(feature, context, language)
    
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_input}
    ]

    try:
        def generate():
            full_resp = ""
            completion = llm_service.get_completion(messages, stream=True)
            for chunk in completion:
                if chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    full_resp += content
                    yield f"data: {content}\n\n"
            
            if feature == 'panic_mode':
                with app.app_context():
                    new_record = PanicRecord(
                        user_id=current_user.id,
                        transcript=user_input,
                        response=full_resp
                    )
                    db.session.add(new_record)
                    db.session.commit()

            yield "data: [DONE]\n\n"
            
        return Response(stream_with_context(generate()), mimetype='text/event-stream')
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/api/transcribe', methods=['POST'])
@login_required
def transcribe():
    if 'audio' not in request.files:
        return jsonify({"status": "error", "message": "No audio file provided"}), 400
    
    audio_file = request.files['audio']
    language = request.form.get('language', 'en')
    
    temp_filename = f"static/audio/{uuid.uuid4()}.wav"
    audio_file.save(temp_filename)
    
    try:
        text = audio_service.transcribe_audio(temp_filename, language)
        return jsonify({"status": "success", "text": text})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
    finally:
        if os.path.exists(temp_filename):
            os.remove(temp_filename)

@app.route('/api/synthesize', methods=['POST'])
@login_required
def synthesize():
    data = request.json
    text = data.get('text')
    language = data.get('language', 'en')
    
    try:
        audio_bytes = audio_service.synthesize_speech(text, language)
        filename = f"audio/{uuid.uuid4()}.mp3"
        filepath = os.path.join(app.static_folder, filename)
        
        with open(filepath, "wb") as f:
            f.write(audio_bytes)
            
        return jsonify({"status": "success", "audio_url": f"/static/{filename}"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/api/simplify-document', methods=['POST'])
@login_required
def simplify_document():
    if 'document' not in request.files:
        return jsonify({"status": "error", "message": "No document provided"}), 400
    
    file = request.files['document']
    language = request.form.get('language', 'en')
    
    try:
        text = ""
        if file.filename.endswith('.pdf'):
            reader = PdfReader(file)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        else:
            # Simple text extraction for non-PDF (plain text)
            text = file.read().decode('utf-8', errors='ignore')

        if not text.strip():
            return jsonify({"status": "error", "message": "Could not extract text from document"}), 400

        # Truncate text for LLM context limits if necessary
        text_preview = text[:4000] 
        
        # Store for follow-up RAG chat (limit to 6000 chars)
        session['doc_context'] = text[:6000]
        session['doc_name'] = file.filename
        
        system_prompt = llm_service.get_prompt_for_feature("document_summarizer", "", language)
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Simplify this document text:\n\n{text_preview}"}
        ]
        
        completion = llm_service.get_completion(messages, stream=False)
        response_text = completion.choices[0].message.content
        return jsonify({
            "status": "success", 
            "response": response_text,
            "doc_name": file.filename
        })

    except Exception as e:
        return jsonify({"status": "error", "message": f"Processing error: {str(e)}"}), 500

@app.route('/api/clear-doc-context', methods=['POST'])
@login_required
def clear_doc_context():
    session.pop('doc_context', None)
    session.pop('doc_name', None)
    return jsonify({"status": "success"})

@app.route('/api/settings', methods=['GET', 'POST'])
@login_required
def manage_settings():
    setting = Setting.query.filter_by(user_id=current_user.id).first()
    if request.method == 'POST':
        data = request.json
        if not setting:
            setting = Setting(user_id=current_user.id)
            db.session.add(setting)
        
        setting.theme = data.get('theme', setting.theme)
        setting.language = data.get('language', setting.language)
        db.session.commit()
        return jsonify({"status": "success", "message": "Settings updated"})
    
    return jsonify({
        "theme": setting.theme if setting else "Formal Navy",
        "language": setting.language if setting else "en"
    })

@app.route('/api/panic/history', methods=['GET'])
@login_required
def get_panic_history():
    records = PanicRecord.query.filter_by(user_id=current_user.id).order_by(PanicRecord.timestamp.desc()).all()
    return jsonify([{
        "id": r.id,
        "transcript": r.transcript,
        "response": r.response,
        "timestamp": r.timestamp.strftime("%Y-%m-%d %H:%M:%S")
    } for r in records])

@app.route('/api/courtroom/upload', methods=['POST'])
@login_required
def courtroom_upload():
    if 'documents' not in request.files:
        return jsonify({"status": "error", "message": "No documents provided"}), 400
    
    files = request.files.getlist('documents')
    if len(files) > 50:
        return jsonify({"status": "error", "message": "Maximum 50 documents allowed"}), 400
    
    all_text = []
    for file in files:
        try:
            text = ""
            if file.filename.endswith('.pdf'):
                reader = PdfReader(file)
                for page in reader.pages:
                    text += page.extract_text() + "\n"
            else:
                text = file.read().decode('utf-8', errors='ignore')
            
            if text.strip():
                all_text.append(text)
        except Exception as e:
            print(f"Error processing {file.filename}: {e}")
            continue
            
    if not all_text:
        return jsonify({"status": "error", "message": "Could not extract text from any documents"}), 400
    
    # Process into RAG
    rag_service.process_case_documents(all_text)
    session['courtroom_context_active'] = True
    session['representing_party'] = request.form.get('party', 'the party')
    
    return jsonify({
        "status": "success", 
        "message": f"Successfully processed {len(all_text)} documents. Representing: {session['representing_party']}"
    })

@app.route('/api/courtroom/analyze', methods=['POST'])
@login_required
def courtroom_analyze():
    if 'audio' not in request.files:
        return jsonify({"status": "error", "message": "No audio provided"}), 400
    
    audio_file = request.files['audio']
    language = request.form.get('language', 'en')
    
    # Transcription
    temp_filename = f"static/audio/{uuid.uuid4()}.wav"
    audio_file.save(temp_filename)
    
    try:
        transcription = audio_service.transcribe_audio(temp_filename, language)
        if not transcription.strip():
            return jsonify({"status": "empty", "message": "No clear speech detected"})
        
        # PARALLEL SEARCH for maximum speed
        with concurrent.futures.ThreadPoolExecutor() as executor:
            case_future = executor.submit(rag_service.search_case_context, transcription)
            legal_future = executor.submit(rag_service.search_legal_context, transcription)
            case_context = case_future.result()
            legal_context = legal_future.result()
            
        # Fetch the party we are representing
        party = session.get('representing_party', 'our client')
        system_prompt = llm_service.get_prompt_for_feature("courtroom_assistant", transcription, language)
        system_prompt += f"\nCRITICAL CONTEXT: You are assisting the counsel representing the {party}. " \
                         f"Your goal is to provide evidence-backed counter-arguments to protect the {party}'s interests."
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"TRANSCRIPTION OF OPPOSING COUNSEL:\n{transcription}\n\nRELEVANT CASE EVIDENCE:\n{case_context}\n\nLEGAL BASIS:\n{legal_context}"}
        ]
        
        def generate():
            # First, send the transcription so the frontend can display it in the Opposing Counsel Feed
            yield f"data: TRANSCRIPT: {transcription}\n\n"
            
            # Now stream the AI strategy
            # Use the higher-level completion method for consistency
            stream = llm_service.get_completion(messages, stream=True, max_tokens=600)
            
            for chunk in stream:
                if chunk.choices[0].delta.content:
                    # Send raw AI response chunks
                    yield f"data: {chunk.choices[0].delta.content}\n\n"
            
            yield "data: [DONE]\n\n"
            
        return Response(stream_with_context(generate()), mimetype='text/event-stream')
        
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
    finally:
        if os.path.exists(temp_filename):
            os.remove(temp_filename)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
