# main.py
from datetime import datetime, date
from typing import List
import json
import os
from fastapi import FastAPI, HTTPException, Body # Импортируем Body
from pydantic import ValidationError # Импорт для обработки ошибок валидации, если нужно
# Импортируем модели из файла models.py
from models import SubscriberRequest, ReasonEnum

app = FastAPI()

# --- Конфигурация ---
JSON_FILE_PATH = "submissions.json"

def save_to_json(data: dict):
    """Сохраняет данные в JSON файл."""
    submissions = []
    if os.path.exists(JSON_FILE_PATH):
        try:
            with open(JSON_FILE_PATH, "r", encoding='utf-8') as f:
                submissions = json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            submissions = []

    submissions.append(data)
    
    with open(JSON_FILE_PATH, "w", encoding='utf-8') as f:
        json.dump(submissions, f, ensure_ascii=False, indent=4, default=str) # default=str для сериализации datetime/date

@app.post("/submit_request/")
async def submit_request(request_: SubscriberRequest = Body(...)): # Явно используем Body(...)
    """
    Принимает обращение абонента и сохраняет в JSON файл.
    """
    # Преобразуем Pydantic модель в словарь с помощью model_dump()
    # Pydantic автоматически сериализует datetime/date в ISO формат
    data_to_save = request_.model_dump() # <-- Используем model_dump() вместо dict()

    # Сохраняем в файл
    save_to_json(data_to_save)

    return {"message": "Обращение успешно сохранено", "data": data_to_save}

# --- Точка входа для запуска ---
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)