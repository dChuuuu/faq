import logging
from fastapi import FastAPI, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from serializers import Question as QuestionSerializer, Answer as AnswerSerializer
from manager import QuestionManager, AnswerManager
from schemas import QuestionSchema, AnswerSchema


logger = logging.getLogger('main')
logger.setLevel(logging.INFO)

formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')


console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(formatter)


logger.addHandler(console_handler)

app = FastAPI()

@app.get('/questions/')
async def get_questions(db: AsyncSession = Depends(get_db)):

    questions = await QuestionManager().get_all(session=db)

    return questions

@app.post('/questions/', response_model=QuestionSchema)
async def create_question(question: QuestionSerializer, db: AsyncSession = Depends(get_db)):

    question_dict = question.model_dump()
    question_dict['text'] = question_dict['text'].strip(' ')
    logger.info(f'Создание вопроса {question_dict["text"]}...')
    question = await QuestionManager().create(question_dict = question_dict, session=db)
    logger.info('Вопрос создан успешно!')
    return question

@app.get('/questions/{id}', response_model=QuestionSchema)
async def get_question(id: int, db: AsyncSession = Depends(get_db)):
    logger.info(f'Получение вопроса с id={id}...')
    question = await QuestionManager().get(id=id, session=db)

    logger.info('Вопрос получен успешно!')
    return question

@app.delete('/questions/{id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_question(id: int, db: AsyncSession = Depends(get_db)):
    logger.info(f'Удаление вопроса с id={id}...')
    await QuestionManager().delete(id=id, session=db)
    logger.info('Вопрос удалён успешно!')

@app.post('/questions/{id}/answer/', response_model=AnswerSchema)
async def create_answer(id: int, answer: AnswerSerializer, db: AsyncSession = Depends(get_db)):

    await QuestionManager().get(id=id, session=db)
    answer_dict = answer.model_dump()
    logger.info(f'Создание ответа к вопросу с id={id} {answer_dict["text"]}...')
    answer_dict['question_id'] = id
    answer = await AnswerManager().create(answer_dict=answer_dict, session=db)
    logger.info('Ответ создан успешно!')
    return answer

@app.get('/answers/{id}', response_model=AnswerSchema)
async def get_answer(id: int, db: AsyncSession = Depends(get_db)):
    logger.info(f'Получение ответа с id={id}...')
    answer = await AnswerManager().get(id=id, session=db)
    logger.info('Ответ получен успешно!')
    return answer

@app.delete('/answers/{id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_answer(id: int, db: AsyncSession = Depends(get_db)):
    logger.info(f'Удаление ответа с id={id}...')
    await AnswerManager().delete(id=id, session=db)
    logger.info('Удаление ответа успешно!')