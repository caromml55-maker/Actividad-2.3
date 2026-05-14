from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

tareas = {}
contador = 1


class Tarea(BaseModel):
    titulo: str
    descripcion: str


@app.get("/tareas")
def obtener_tareas():
    return tareas


@app.get("/tareas/{id}")
def obtener_tarea(id: int):

    if id not in tareas:
        raise HTTPException(
            status_code=404,
            detail="Tarea no encontrada"
        )

    return tareas[id]


@app.post("/tareas")
def crear_tarea(tarea: Tarea):

    global contador

    nueva = {
        "id": contador,
        "titulo": tarea.titulo,
        "descripcion": tarea.descripcion,
        "estado": "pendiente"
    }

    tareas[contador] = nueva
    contador += 1

    return nueva


@app.put("/tareas/{id}")
def completar_tarea(id: int):

    if id not in tareas:
        raise HTTPException(
            status_code=404,
            detail="Tarea no encontrada"
        )

    tareas[id]["estado"] = "completada"

    return tareas[id]


@app.delete("/tareas/{id}")
def eliminar_tarea(id: int):

    if id not in tareas:
        raise HTTPException(
            status_code=404,
            detail="Tarea no encontrada"
        )

    eliminado = tareas.pop(id)

    return {
        "mensaje": "Tarea eliminada",
        "tarea": eliminado
    }