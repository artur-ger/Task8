# models.py (новая версия с @field_validator)
from datetime import datetime, date
from enum import Enum
from typing import List
from pydantic import BaseModel, Field, EmailStr, field_validator # Импортируем field_validator
import re


class ReasonEnum(str, Enum):
    NO_INTERNET = "нет доступа к сети"
    PHONE_NOT_WORKING = "не работает телефон"
    NO_EMAILS = "не приходят письма"


class SubscriberRequest(BaseModel):
    # Используем pattern вместо regex
    last_name: str = Field(..., pattern=r'^[А-ЯЁ][а-яё]*$', description="Фамилия с заглавной буквы, только кириллица")
    first_name: str = Field(..., pattern=r'^[А-ЯЁ][а-яё]*$', description="Имя с заглавной буквы, только кириллица")
    birth_date: date = Field(..., description="Дата рождения в формате YYYY-MM-DD")
    phone_number: str = Field(..., pattern=r'^\+?\d{10,15}$', description="Номер телефона")
    email: EmailStr = Field(..., description="Адрес электронной почты")
    reason: ReasonEnum = Field(..., description="Причина обращения")
    discovery_datetime: datetime = Field(..., description="Дата и время обнаружения проблемы")
    reasons: List[ReasonEnum] = Field(default=[], description="Список причин обращения")

    @field_validator('last_name', 'first_name') # <-- Новый декоратор
    @classmethod # @field_validator требует, чтобы метод был классовым
    def validate_cyrillic_name(cls, v): # Сигнатура остается похожей, но может использовать `info`
        if not re.match(r'^[А-ЯЁ][а-яё]*$', v):
            raise ValueError('Должно начинаться с заглавной буквы и содержать только кириллические символы')
        return v.title() # Приводим к формату "С заглавной буквы", если нужно строгое форматирование