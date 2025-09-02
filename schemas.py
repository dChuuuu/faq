from serializers import Question, Answer
from datetime import datetime
from typing import Optional

class QuestionSchema(Question):
    id: int
    created_at: datetime
    answers: Optional[list] = None


class AnswerSchema(Answer):
    id: int
    question_id: int
    created_at: datetime

