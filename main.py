# Arquivo principal que inicializa a aplicacao FastAPI, cria as tabelas e registra os roteadores.

from fastapi import FastAPI
from infrastructure.database.connection import engine, Base
from presentation.routes import client_routes, webhook_routes

# Criacao das tabelas no banco de dados local SQLite
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Mundo Invest - Integração Pipefy API")

# Registro estrito dos roteadores separados
app.include_router(client_routes.router)
app.include_router(webhook_routes.router)