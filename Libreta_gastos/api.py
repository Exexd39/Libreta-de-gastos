from fastapi import FastAPI
from gastos import listar_gastos

app = FastAPI()

@app.get("/gastos")
def ver_gastos():
    return listar_gastos()