from fastapi import HTTPException, status
from sqlalchemy import select, inspect

from models import Question, Answer
from sqlalchemy.ext.asyncio import AsyncSession
from schemas import QuestionSchema


class QuestionManager(Question):

    async def create(self, question_dict: dict, session: AsyncSession):
        question = Question(**question_dict)
        session.add(question)

        try:
            await session.commit()
            await session.refresh(question)

        except Exception as e:
            await session.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"{e}"
            )
        return question

    async def get(self, id: int, session: AsyncSession):
        stmt = select(Question).where(Question.id == id)
        result = await session.execute(stmt)
        question = result.scalar_one_or_none()

        if question:

            stmt = select(Answer).where(Answer.question_id == id)
            result = await session.execute(stmt)
            answers = result.scalars().all()


            if answers:
                question = {q.key: getattr(question, q.key) for q in inspect(question).mapper.column_attrs}

                question['answers'] = []
                for answer in answers:
                    answer = {a.key: getattr(answer, a.key) for a in inspect(answer).mapper.column_attrs}

                    question['answers'].append(answer)
                question = QuestionSchema(**question)

            #except
            return question

        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail='Вопрос не найден')

    async def get_all(self, session: AsyncSession):
        stmt = select(Question)

        try:
            result = await session.execute(stmt)
            questions = result.scalars().all()
        except Exception as e:
            raise HTTPException(detail={'error': f'{e}'}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return questions

    async def delete(self, id: int, session: AsyncSession):

        stmt = select(Question).where(Question.id == id)
        result = await session.execute(stmt)
        question = result.scalar_one_or_none()
        if question:
            await session.delete(question)
            await session.commit()
            return question
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail='Вопрос не найден')


class AnswerManager(Answer):
    async def create(self, answer_dict: dict, session: AsyncSession):
        answer = Answer(**answer_dict)
        session.add(answer)

        try:
            await session.commit()
            await session.refresh(answer)

        except Exception as e:
            await session.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"{e}"
            )
        return answer

    async def get(self, id: int, session: AsyncSession):
        stmt = select(Answer).where(Answer.id == id)
        result = await session.execute(stmt)
        answer = result.scalar_one_or_none()

        if answer:
            return answer

        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail='Ответ не найден')

    async def delete(self, id: int, session: AsyncSession):

        stmt = select(Answer).where(Answer.id == id)
        result = await session.execute(stmt)
        answer = result.scalar_one_or_none()
        if answer:
            await session.delete(answer)
            await session.commit()
            return answer
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail='Ответ не найден')

