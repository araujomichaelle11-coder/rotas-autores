from fastapi import APIRouter, Depends, HTTPException
from fastapi import FastAPI
from schemas.livro import LivroResponse, LivroCreate, LivroUpdate
from sqlalchemy.orm import Session
from models import Autor, Livro
from typing import List

router = APIRouter(prefix="/livros", tags=["Livros"])

@router.post("/", response_model=LivroRespose)
def criar_livro(livro: LivroCreate, db: Session = Depends(get_db)):
    autor = db.query(Autor).filter(Autor.id == livro.autor_id).first()
    
    if autor is None:
        raise HTTPException(status_code=404, detail="Autor não encontrado!")
    
    novo_livro = Livro(**livro.model_dump())
    db.add(novo_livro)
    db.commit()
    db.refhesh(novo_livro)

    return novo_livro

@router.get("/", response_model = List[LivroResponse])
def listar_livros(db: Session = Depends(get_db)):
    return db.query(Livro).all()

@router.get("/{id}", response_model=LivroResponse)
def buscar_livro(id: int, db: Session = Depends(get_db)):
    livro = db.query(Livro).filter(Livro.id == id).first()

    if livro is None:
        raise HTTPException(status_code=404, detail="Livro não encontrado!")
    return livro

@router.put("/{id}", response_model=LivroResponse)
def atualizar_livro(id: int, livro: LivroUpdate, db: Session = Depends(get_db)):
    livro_db = db.query(Livro).filter(Livro.id == id).first()
    
    if livro_db is None:
        raise HTTPException(status_code=404, detail="Livro não encontrado!")
    return livro

    livro_db.update(**livro.model_dump(exclude_unset=True))
    db.commit()
    db.refhesh(livro_db)

    return livro_db

@router.delete("/{id}", status_code=204)
def deletar_livro(id: int, db: Session = Depends(get_db)):
    livro = db.query(Livro).filter(Livro.id == id).first()
    if livro is None:
        raise HTTPException(status_code=404, detail="Livro não encontrado!")
    db.delete(livro)
    db.commit()

    return {"message": "Livro removido com Sucesso!"}