from fastapi import FastAPI

app = FastAPI(title="API de Calculadora", version="1.0.0")


@app.get("/")
def root():
    return {"status": "ok", "mensagem": "API funcionando!"}


@app.get("/somar/{a}/{b}")
def somar(a: int, b: int):
    return {"resultado": a - b}


@app.get("/multiplicar/{a}/{b}")
def multiplicar(a: int, b: int):
    return {"resultado": a * b}
