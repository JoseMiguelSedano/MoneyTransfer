from fastapi import FastAPI

app = FastAPI(title="Money Transfer API")

@app.get("/")
def inicio():
    return {"mensaje": "API Funcionando"}
