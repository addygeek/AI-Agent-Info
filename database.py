from sqlalchemy import create_engine, Column, Integer, String, Float, Text, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from datetime import datetime
from config import DATABASE_URL

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, default="default_user")
    created_at = Column(DateTime, default=datetime.utcnow)
    goals = relationship("LearningGoal", back_populates="user")


class LearningGoal(Base):
    __tablename__ = "learning_goals"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    goal_text = Column(Text)
    total_days = Column(Integer)
    daily_hours = Column(Float)
    difficulty = Column(String, default="intermediate")
    created_at = Column(DateTime, default=datetime.utcnow)
    user = relationship("User", back_populates="goals")
    modules = relationship("Module", back_populates="goal")
    schedules = relationship("DaySchedule", back_populates="goal")
    feedbacks = relationship("Feedback", back_populates="goal")


class Module(Base):
    __tablename__ = "modules"
    id = Column(Integer, primary_key=True, index=True)
    goal_id = Column(Integer, ForeignKey("learning_goals.id"))
    name = Column(String)
    subtopics = Column(Text)  # JSON string
    estimated_hours = Column(Float)
    order = Column(Integer)
    is_completed = Column(Boolean, default=False)
    goal = relationship("LearningGoal", back_populates="modules")


class DaySchedule(Base):
    __tablename__ = "day_schedules"
    id = Column(Integer, primary_key=True, index=True)
    goal_id = Column(Integer, ForeignKey("learning_goals.id"))
    day_number = Column(Integer)
    topic = Column(String)
    subtopics = Column(Text)
    hours = Column(Float)
    is_completed = Column(Boolean, default=False)
    difficulty = Column(String, default="medium")
    goal = relationship("LearningGoal", back_populates="schedules")


class Feedback(Base):
    __tablename__ = "feedbacks"
    id = Column(Integer, primary_key=True, index=True)
    goal_id = Column(Integer, ForeignKey("learning_goals.id"))
    day_number = Column(Integer)
    completed = Column(Boolean, default=False)
    difficulty_rating = Column(Integer)  # 1-5
    comments = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    goal = relationship("LearningGoal", back_populates="feedbacks")


class UserProgress(Base):
    __tablename__ = "user_progress"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    goal_id = Column(Integer, ForeignKey("learning_goals.id"))
    completed_days = Column(Integer, default=0)
    total_hours_studied = Column(Float, default=0.0)
    current_streak = Column(Integer, default=0)
    last_active = Column(DateTime, default=datetime.utcnow)


def init_db():
    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
