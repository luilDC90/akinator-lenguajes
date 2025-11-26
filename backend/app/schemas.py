from pydantic import BaseModel
from typing import List, Optional


class TechnologyBase(BaseModel):
    name: str
    description: str
    category: str


class Technology(TechnologyBase):
    id: int

    class Config:
        from_attributes = True


class CharacteristicBase(BaseModel):
    question: str
    category: str
    description: Optional[str] = None


class Characteristic(CharacteristicBase):
    id: int

    class Config:
        from_attributes = True


class AnswerRequest(BaseModel):
    session_id: int
    answer: Optional[bool] = None  # None = "No sé", True = "Sí", False = "No"


class GameSessionResponse(BaseModel):
    session_id: int
    question: Optional[str] = None
    question_description: Optional[str] = None
    status: str
    possible_count: int
    result: Optional[Technology] = None


class StartGameResponse(BaseModel):
    session_id: int
    question: str
    question_description: Optional[str] = None


class UpdateCharacteristicRequest(BaseModel):
    answer: bool  # True = Sí, False = No (no se acepta None)
    reason: Optional[str] = None  # Justificación del por qué es V o F
