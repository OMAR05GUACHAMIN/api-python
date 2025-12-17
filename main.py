from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import Contacto
from data import contactos

app = FastAPI(title="API de Contactos")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def inicio():
    return {"mensaje": "API de Contactos activa"}

# CREAR
@app.post("/contactos")
def crear_contacto(contacto: Contacto):
    contactos.append(contacto)
    return contacto

# LISTAR
@app.get("/contactos")
def listar_contactos():
    return contactos

# OBTENER UNO
@app.get("/contactos/{contacto_id}")
def obtener_contacto(contacto_id: int):
    for c in contactos:
        if c.id == contacto_id:
            return c
    raise HTTPException(status_code=404, detail="Contacto no encontrado")

# ACTUALIZAR
@app.put("/contactos/{contacto_id}")
def actualizar_contacto(contacto_id: int, contacto_actualizado: Contacto):
    for i, c in enumerate(contactos):
        if c.id == contacto_id:
            contactos[i] = contacto_actualizado
            return contacto_actualizado
    raise HTTPException(status_code=404, detail="Contacto no encontrado")

# ELIMINAR
@app.delete("/contactos/{contacto_id}")
def eliminar_contacto(contacto_id: int):
    for c in contactos:
        if c.id == contacto_id:
            contactos.remove(c)
            return {"mensaje": "Contacto eliminado"}
    raise HTTPException(status_code=404, detail="Contacto no encontrado")

@app.get("/contactos/buscar/{nombre}")
def buscar_contacto(nombre: str):
    resultados = []
    for c in contactos:
        if nombre.lower() in c.nombre.lower():
            resultados.append(c)
    return resultados
