from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin

db = SQLAlchemy()
ma = Marshmallow()

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    cases = db.relationship('Case', backref='user', lazy=True, cascade="all, delete-orphan")
    settings = db.relationship('Setting', backref='user', uselist=False, cascade="all, delete-orphan")

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Setting(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    theme = db.Column(db.String(50), default="Formal Navy")
    language = db.Column(db.String(10), default="en")

class Case(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    case_type = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(50), default="Open")
    events = db.relationship('TimelineEvent', backref='case', lazy=True, cascade="all, delete-orphan")
    facts = db.relationship('LegalMemory', backref='case', lazy=True, cascade="all, delete-orphan")

class TimelineEvent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    case_id = db.Column(db.Integer, db.ForeignKey('case.id'), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    event_description = db.Column(db.Text, nullable=False)
    actor = db.Column(db.String(100)) # e.g., Police, Lawyer, Opponent

class LegalMemory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    case_id = db.Column(db.Integer, db.ForeignKey('case.id'), nullable=False)
    key_fact = db.Column(db.String(255), nullable=False)
    fact_value = db.Column(db.Text)
    category = db.Column(db.String(100)) # e.g., Evidence, Obligation, Risk

class PanicRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    transcript = db.Column(db.Text, nullable=False)
    response = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

# --- Justice Quest Game Models ---

class PlayerProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), unique=True, nullable=False)
    display_name = db.Column(db.String(100), default="Citizen")
    avatar = db.Column(db.String(50), default="citizen")
    xp = db.Column(db.Integer, default=0)
    level = db.Column(db.Integer, default=1)
    level_title = db.Column(db.String(60), default="CITIZEN")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class PlayerProgress(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), unique=True, nullable=False)
    missions_completed = db.Column(db.Integer, default=0)
    evidence_discovered_count = db.Column(db.Integer, default=0)
    documents_understood_count = db.Column(db.Integer, default=0)
    concepts_learned = db.Column(db.Text, default="[]")
    resources_discovered = db.Column(db.Text, default="[]")
    roadmaps_explored = db.Column(db.Integer, default=0)
    daily_challenge_last_date = db.Column(db.String(20), default="")
    daily_challenge_streak = db.Column(db.Integer, default=0)

class Mission(db.Model):
    id = db.Column(db.String(60), primary_key=True)
    order_index = db.Column(db.Integer, nullable=False)
    title = db.Column(db.String(150), nullable=False)
    location_id = db.Column(db.String(60), nullable=False)
    location_name = db.Column(db.String(100), nullable=False)
    difficulty = db.Column(db.String(30), default="Beginner")
    xp_reward = db.Column(db.Integer, default=100)
    summary = db.Column(db.Text, nullable=False)
    is_active = db.Column(db.Boolean, default=True)

class MissionProgress(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    mission_id = db.Column(db.String(60), db.ForeignKey('mission.id'), nullable=False)
    status = db.Column(db.String(30), default="available") # locked, available, in_progress, completed
    current_node = db.Column(db.String(60), default="intro")
    trust_score = db.Column(db.Integer, default=50)
    discovered_evidence = db.Column(db.Text, default="[]")
    completed_objectives = db.Column(db.Text, default="[]")
    xp_earned = db.Column(db.Integer, default=0)
    started_at = db.Column(db.DateTime)
    completed_at = db.Column(db.DateTime)
    __table_args__ = (db.UniqueConstraint('user_id', 'mission_id', name='_user_mission_uc'),)

class PlayerDecision(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    mission_id = db.Column(db.String(60), db.ForeignKey('mission.id'), nullable=False)
    node_id = db.Column(db.String(60), nullable=False)
    choice_id = db.Column(db.String(60), nullable=False)
    choice_text = db.Column(db.Text, nullable=False)
    consequence_summary = db.Column(db.Text)
    xp_awarded = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Achievement(db.Model):
    id = db.Column(db.String(60), primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    icon = db.Column(db.String(20), default="🏅")
    xp_bonus = db.Column(db.Integer, default=50)
    criteria_type = db.Column(db.String(60), nullable=False)

class PlayerAchievement(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    achievement_id = db.Column(db.String(60), db.ForeignKey('achievement.id'), nullable=False)
    unlocked_at = db.Column(db.DateTime, default=datetime.utcnow)
    __table_args__ = (db.UniqueConstraint('user_id', 'achievement_id', name='_user_ach_uc'),)

class LearningHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    source = db.Column(db.String(40), nullable=False) # mission, simulator, companion, daily, document
    topic = db.Column(db.String(150), nullable=False)
    summary = db.Column(db.Text)
    xp_awarded = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

def init_db(app):
    db.init_app(app)
    with app.app_context():
        db.create_all()
