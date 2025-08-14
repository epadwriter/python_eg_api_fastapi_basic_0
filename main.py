from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

class Libro(BaseModel):
    id: Optional[int] = None
    titulo: str
    autor: str
    anio_publicacion: int
    genero: str
    disponible: bool = True

libros_db = []
next_id = 1

#Endpoint de Bienvenida
@app.get("/")
async def root():
    return {"mensaje": "¡Bienvenido a la API de tu Biblioteca!"}

#Endpoint: Crear un Libro (POST) 
@app.post("/libros/", status_code=201)
async def crear_libro(libro: Libro):
    global next_id
    libro.id = next_id
    next_id += 1
    libros_db.append(libro)
    return libro

#Endpoint: Obtener Todos los Libros (GET)
@app.get("/libros/", response_model=List[Libro])
async def obtener_libros():
    return libros_db

#Endpoint: Obtener un Libro por ID (GET con parámetro de ruta)
@app.get("/libros/{libro_id}", response_model=Libro)
async def obtener_libro_por_id(libro_id: int):
    for libro in libros_db:
        if libro.id == libro_id:
            return libro
    raise HTTPException(status_code=404, detail="Libro no encontrado")

#Endpoint: Actualizar un Libro (PUT)
@app.put("/libros/{libro_id}", response_model=Libro)
async def actualizar_libro(libro_id: int, libro_actualizado: Libro):
    # Buscamos el libro por su ID
    for idx, libro_existente in enumerate(libros_db):
        if libro_existente.id == libro_id:
            # Actualizamos todos los atributos del libro existente con los del libro_actualizado
            # Aseguramos que el ID no cambie si el usuario lo envía diferente
            libro_actualizado.id = libro_id
            libros_db[idx] = libro_actualizado
            return libro_actualizado
    raise HTTPException(status_code=404, detail="Libro no encontrado para actualizar")

# Endpoint: Eliminar un Libro (DELETE) 
@app.delete("/libros/{libro_id}", status_code=204) # status_code=204 indica "No Content" (éxito, pero sin cuerpo de respuesta)
async def eliminar_libro(libro_id: int):
    global libros_db # Necesitamos modificar la lista global
    # Usamos una comprensión de lista para crear una nueva lista sin el libro a eliminar
    libros_db_temp = [libro for libro in libros_db if libro.id != libro_id]

    if len(libros_db_temp) < len(libros_db): # Si la longitud cambió, significa que eliminamos
        libros_db = libros_db_temp # Actualizamos la lista global con la nueva lista sin el libro
        return # FastAPI maneja el 204 automáticamente para DELETE
    raise HTTPException(status_code=404, detail="Libro no encontrado para eliminar")