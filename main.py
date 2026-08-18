from fastapi import fastapi
from database import Base, engine
from router.autor import router as autor_router

Base.metadata.create_all(bind=engine)

app = FastAPi()

app.include.router(autor_router)
