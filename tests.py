import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport
from fastapi import status
from main import app


@pytest.mark.asyncio
async def test_create_get_delete_question():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        # Создать вопрос
        response = await ac.post("/questions/", json={"text": "Тестовый вопрос"})
        assert response.status_code == status.HTTP_200_OK
        question = response.json()
        assert question["text"] == "Тестовый вопрос"
        question_id = question["id"]

        # Получить вопрос
        response = await ac.get(f"/questions/{question_id}")
        assert response.status_code == status.HTTP_200_OK
        assert response.json()["id"] == question_id

        # Получить список вопросов
        response = await ac.get("/questions/")
        assert response.status_code == status.HTTP_200_OK
        assert any(q["id"] == question_id for q in response.json())

        # Удалить вопрос
        response = await ac.delete(f"/questions/{question_id}")
        assert response.status_code == status.HTTP_204_NO_CONTENT

        # Проверить, что вопрос удалён
        response = await ac.get(f"/questions/{question_id}")
        assert response.status_code == status.HTTP_404_NOT_FOUND

        # Создать вопрос для ответа
        response = await ac.post("/questions/", json={"text": "Тестовый вопрос"})
        assert response.status_code == status.HTTP_200_OK
        question_id = response.json()["id"]

        # Создать ответ
        response = await ac.post(f"/questions/{question_id}/answer/", json={"text": "Ответ тестовый",
                                                                            "user_id": "f2596288-4238-4017-a2dc-414b76cf51f0"})
        assert response.status_code == status.HTTP_200_OK
        answer = response.json()
        assert answer["text"] == "Ответ тестовый"
        answer_id = answer["id"]

        # Получить ответ
        response = await ac.get(f"/answers/{answer_id}")
        assert response.status_code == status.HTTP_200_OK
        assert response.json()["id"] == answer_id

        # Удалить ответ
        response = await ac.delete(f"/answers/{answer_id}")
        assert response.status_code == status.HTTP_204_NO_CONTENT

        # Проверить, что ответ удалён
        response = await ac.get(f"/answers/{answer_id}")
        assert response.status_code == status.HTTP_404_NOT_FOUND

        # Добавить ответ для проверки каскадного удаления
        response = await ac.post(f"/questions/{question_id}/answer/", json={"text": "Ответ тестовый",
                                                                            "user_id": "f2596288-4238-4017-a2dc-414b76cf51f0"})
        assert response.status_code == status.HTTP_200_OK
        answer = response.json()
        assert answer["text"] == "Ответ тестовый"
        answer_id = answer["id"]

        # Удалить вопрос
        response = await ac.delete(f"/questions/{question_id}")
        assert response.status_code == status.HTTP_204_NO_CONTENT

        # Проверить, что ответ удалён
        response = await ac.get(f"/answers/{answer_id}")
        assert response.status_code == status.HTTP_404_NOT_FOUND
