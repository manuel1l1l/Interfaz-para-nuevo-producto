from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from app.routes.productos import router as productos_router
from app.core.exceptions import validation_exception_handler
from app.core.cofig import config

app = FastAPI(
    title="Proyecto Inventario",
    description="API para gestión de inventario con Supabase",
    version="1.0.0"
)

# Registrar manejador de excepciones
app.add_exception_handler(RequestValidationError, validation_exception_handler)

# Incluir rutas
app.include_router(productos_router)

@app.get("/")
def root():
    return {"message": "API de Inventario funcionando correctamente"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)