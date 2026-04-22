from fastapi import Request 
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

MENSAJES_ERROR = {
    
    
    "list_productos": {
        "limit": {
            "int_parsing": "El limite debe ser un número entero",
            "greater_than_equal": "El limite debe ser mayor o igual a 1",
            "less_than_equal": "El limite debe ser menor o igual a 200"
        },
        "offset": {
            "int_parsing": "El offset debe ser un número entero",
            "greater_than_equal": "El offset debe ser mayor o igual a 0"
        }
    }
}
async def validation_exception_handler(request:Request, exc:RequestValidationError):
    errors=[]
    ruta_obj=request.scope.get("route")
    ruta_name=getattr(ruta_obj,"name","")
    print(ruta_name)   
    print(exc.errors())
    for error in exc.errors():
        parametro=error["loc"][-1]
        tipo=error["type"]
        ruta_dicc=MENSAJES_ERROR.get(ruta_name,{})
        parametro_dicc=ruta_dicc.get(parametro, {}) 
        mensaje_dicc=parametro_dicc.get(tipo,f"Error en el parametro {parametro}") 
        errors.append(mensaje_dicc)
    return JSONResponse(
        status_code=422,
        content={"detail":errors}
    )