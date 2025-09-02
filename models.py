from sqlalchemy import Column, Integer, Text, DateTime, ForeignKey, String, Index
from database import Base
from datetime import datetime


class Question(Base):
    __tablename__ = 'questions'

    id = Column(Integer, unique=True, primary_key=True)
    text = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.now())


class Answer(Base):
    __tablename__ = 'answers'

    id = Column(Integer, unique=True, primary_key=True)
    question_id = Column(Integer, ForeignKey('questions.id', ondelete='CASCADE'))
    user_id = Column(String, nullable=False)
    text = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.now())

    __table_args__ = (
        Index('ix_answers_question_id', 'question_id'),
    )

