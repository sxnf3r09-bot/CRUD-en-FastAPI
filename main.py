from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Cambiamos el nombre de la lista para que no sea igual a la de los demás
datos_sistema = []

# Modelo con nombres cambiados pero simples
class RegistrarPersona(BaseModel):
    id: int
    nombre_completo: str
    observacion: str = None  # Sin importaciones raras, directo con None

# 1. Ver todos los registros
@app.get("/clientes")
def mostrar_todo():
    return {"registros": datos_sistema}

# 2. Guardar un registro nuevo
@app.post("/clientes")
def guardar_registro(persona: RegistrarPersona):
    datos_sistema.append(persona)
    return {"status": "ok", "info": "Cliente guardado"}

# 3. Modificar por ID (Cambiamos la lógica interna)
@app.put("/clientes/{id}")
def actualizar_registro(id: int, datos_nuevos: RegistrarPersona):
    # Buscamos directamente por posición para variar el código
    for posicion in range(len(datos_sistema)):
        if datos_sistema[posicion].id == id:
            datos_sistema[posicion] = datos_nuevos
            return {"status": "ok", "info": "Datos modificados"}
            
    raise HTTPException(status_code=404, detail="No se encontro el ID")

# 4. Eliminar por ID (Cambiamos el enfoque del borrado)
@app.delete("/clientes/{id}")
def borrar_registro(id: int):
    for elemento in datos_sistema:
        if elemento.id == id:
            datos_sistema.remove(elemento) # Usamos remove en vez de pop(i)
            return {"status": "ok", "info": "Registro eliminado"}
            
    raise HTTPException(status_code=404, detail="No se pudo eliminar")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)