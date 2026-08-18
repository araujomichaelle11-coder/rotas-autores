from pydantic import BaseModel
from datetime import date
from typing import Optional

class AutorCreate(BaseModel):
    nome: str
    data_nascimento: date
    cpf: str
    email:str

class AutorUpdate(BaseModel):
    nome: Optional[str] = None
    data_nascimento: Optional[date] = None
    cpf: Optional[str] = None
    email: Optional[str] = None

class AutorResponse(BaseModel):
    nome: str
    data_nascimento: date
    cpf: str
    email:str

    class Config:
        from_attributes = True
