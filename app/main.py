from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.db.session import engine
from app.db.base import Base


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifecycle da aplicação.
    Tudo dentro de lifespan acontece na ordem:

    1. Antes do servidor iniciar → criar tabelas
    2. yield → servidor rodando normalmente
    3. Depois de desligar → limpeza, fechar conexões, etc (se necessário)
    """
    print("Iniciando API... criando tabelas (se não existirem).")
    Base.metadata.create_all(bind=engine)

    yield

    print("Finalizando API...")  # Aqui daria pra fechar conexões, etc.


app = FastAPI(
    title="Order System API",
    version="1.0",
    lifespan=lifespan
)


@app.get("/")
def root():
    return {"message": "API funcionando com lifespan!"}
