from fastapi import HTTPException, status
from pydantic import BaseModel, field_validator
import uuid


class Question(BaseModel):
    text: str

    @field_validator('text')
    @classmethod
    def validate_text(cls, text):
        text = text.strip(' ')
        letters = [char for char in text if char.isalpha()]
        if not letters or len(letters) < 5:
            raise HTTPException(detail='Текст должен содержать минимум 5 букв', status_code=status.HTTP_400_BAD_REQUEST)
        return text

class Answer(BaseModel):
    user_id: str
    text: str

    @field_validator('user_id')
    @classmethod
    def validate_user_id(cls, user_id):
        try:
            uuid.UUID(user_id)
            return user_id
        except ValueError:
            raise HTTPException(detail=f'user_id должен соответствовать формату uuid4. Например, {uuid.uuid4()}', status_code=status.HTTP_400_BAD_REQUEST)

    @field_validator('text')
    @classmethod
    def validate_text(cls, text):
        text = text.strip(' ')
        letters = [char for char in text if char.isalpha()]
        if not letters or len(letters) < 5:
            raise HTTPException(detail='Текст должен содержать минимум 5 букв', status_code=status.HTTP_400_BAD_REQUEST)
        return text