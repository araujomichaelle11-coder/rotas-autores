from pydant import Base
from datetime import date
from typing import Optional

class LivroCreate(BaseModel):
    autor: int
    titulo: str
    data_lancamento: date
    paginas: int
    genero: str

class LivroUpdate(BaseModel):
    titulo: Optional[str] = None
    data_lancamento: Optional[date] = None
    paginas: Optional[int] = None
    genero: Optional[str] = None

class LivroResponse(BaseModel):
    id: int
    titulo: str
    data_lancamento: date
    paginas: int
    genero: str

    class Config:
        from_attributes = True