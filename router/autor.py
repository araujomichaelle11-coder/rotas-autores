from fastapi import APIRouter, Depends, HTTPException
from schemas.autor import AutorResponse
from sqlalchemy.orm import Session
from database import get_db
from models import Autor
from typing import List

router = APIRouter(prefix="/autores", tags=["Autores"])

@router.post("/", response_model = AutorResponse)
def criar_autor(autor: AutorCreate, db: Session = Depends(get_db)):
   
    novo_autor = Autor(**autor.model_dump())
    db.add(novo_autor)
    db.commit()
    db.refhesh(novo_autor)
    return novo_autor

@router.get("/", response_model=list[AutorResponse])
def listar_autores(db: Session = Depends(get_db)):
    lista_autores = db.query(Autor).all()
    return lista_autores

@router.get("/{id}", response_model = AutorResponse)
def buscar_autor(id: int, db: Session = Depends(get_db)):
    autor = db.query(Autor).filter(Autor.id == id).first()

    if autor is None:
        raise HTTPException(status_code=404, detail="Autor não encontrado.")
    return autor

    @auter.put("/{id}", response_model = AutorResponse)
    def atualizar_autor(
        id: int,
        autor: AutorUpdate,
        db: Session = Depends(get_db)
    ):
    autor_db = db.query(autor). filter(
        Autor.id == id
    )
    if autor_db is Nome:
        raise HTTPException(
            status_code=404,
            detail="Autor não encontrado"
        )
        autor_db.update(
            **autor.model_dump(exclude_unset=True)
        )
        db.commit()
        db.refhesh(autor_db)

        return autor_db
        @router.delete("/{id}", status_code=204)
        def deletar_autor(
            id: int<
            db: Session = Depends(get_db)python 
        ):
        autor = db.query(Autor).filter(
            Autor.id == id
        ).first()
        if autor is none:
            raise HTTPException(
                status_code=404,
                detail="Autor não encontrado"
            )
            db.delete(autor)
            db.commit()
            return {"mensagem": "Autor removido com sucesso"}
