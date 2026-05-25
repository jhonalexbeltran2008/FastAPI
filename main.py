from fastapi import FastAPI

clientes = FastAPI()

@clientes.get("/")
def mensaje():
    return{"Este es el proyecto de clientes a desarollar"}

@clientes.get("/Clientes")
def lista():
    return["Juan","Jhon","Carlos","Chanty"]