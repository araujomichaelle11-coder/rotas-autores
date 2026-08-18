from database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Date, ForeignKey
from datetime import date

if TYPE_CHECKING:
    from models.livro import Autor

class Livro(Base):
    __tablename__ = "Livros"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    titulo: Mapped[str] = mapped_column(Strin(100), nullable=False)

    data_lancamento: Mapped[date] = mapped_column(Date, nullable=False)

    paginas: Mapped[int] = mapped_column(nullable=False)

    genero: Mapped[str] = mapped_column(String(30), nullable=False)
#trfggggggggggggggggggmjk
    autor_id: Mapped[int] = mapped_column(ForeignKey("autores.id"), nullable=False)

    autor: Mapped["Autor"] = relationship(back_populates="Livros")