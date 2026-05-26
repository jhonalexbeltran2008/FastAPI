from fastapi import FastAPI

clientes = FastAPI()

@clientes.get("/")
def mensaje():
    return{"Este es el proyecto de clientes a desarollar"}

@clientes.get("/Clientes")
def lista():
    return[       
{
  "id": 1,
  "nombre": "Jhon",
  "apellido": "Beltran",
  "correo": "jhonaB1@gmail.com",
  "telefono": "3214567890",
},
{
  "id": 2,
  "nombre": "Chanty",
  "apellido": "Suarez",
  "correo": "Chantyyyyy2@gmail.com",
  "telefono": "3210987654",
},
{
  "id": 3,
  "nombre": "Fernando",
  "apellido": "Murcia",
  "correo": "FernaM132@gmail.com",
  "telefono": "3211234509",
}
]
