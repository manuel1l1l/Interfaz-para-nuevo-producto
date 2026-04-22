from uuid import UUID
from fastapi import HTTPException
from fastapi.encoders import jsonable_encoder
from app.core.supabase_client import get_supabase_client
from app.core.cofig import config # Recuerda renombrar a config si lo prefieres después
from postgrest import CountMethod

def _table():
    """Helper para obtener la referencia a la tabla de Supabase."""
    sb = get_supabase_client()
    return sb.schema(config.supabase_schema).table(config.supabase_table)

def list_products(limit: int = 100, offset: int = 0):
    try:
        # Consultamos a Supabase con rango para paginación
        res = _table().select("*", count=CountMethod.exact).range(offset, offset + limit - 1).execute()
        
        # Si no hay datos, devolvemos lista vacía en lugar de lanzar error 404
        # Esto es mejor para el frontend (Flet)
        items = res.data if res.data else []
        total = res.count if res.count is not None else 0
        
        return {"items": items, "total": total}
    
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error en la base de datos al listar: {str(e)}"
        )

def get_product(product_id: UUID):
    try:
        res = _table().select("*").eq("id", str(product_id)).execute()
        
        if not res.data:
            raise HTTPException(
                status_code=404, 
                detail=f"Producto con ID {product_id} no encontrado"
            )
        
        return {"item": res.data[0]}
    
    except HTTPException:
        # Re-lanzamos la excepción 404 para que no la atrape el Exception genérico
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error al buscar el producto: {str(e)}"
        )

def create_product(datos: dict):
    try:
        if not datos:
            raise HTTPException(status_code=400, detail="No se enviaron datos")
        
        # Aseguramos que los datos sean serializables (fechas, UUIDs, etc)
        datos_json = jsonable_encoder(datos)
        res = _table().insert(datos_json).execute()
        
        if not res.data:
            raise HTTPException(status_code=500, detail="No se pudo crear el registro")
            
        return {"item": res.data[0]}
        
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error al insertar en Supabase: {str(e)}"
        )

def update_product(product_id: UUID, datos: dict):
    try:
        if not datos:
            raise HTTPException(status_code=400, detail="Nada que actualizar")
        
        datos_json = jsonable_encoder(datos)
        res = _table().update(datos_json).eq("id", str(product_id)).execute()
        
        if not res.data:
            raise HTTPException(
                status_code=404, 
                detail="No se encontró el producto para actualizar"
            )
            
        return {"item": res.data[0]}
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error al actualizar: {str(e)}"
        )

def delete_product(product_id: UUID):
    try:
        res = _table().delete().eq("id", str(product_id)).execute()
        
        # Supabase no lanza error si borras algo que no existe, 
        # simplemente devuelve una lista vacía.
        return {"deleted": True, "id": str(product_id)}
        
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error al eliminar: {str(e)}"
        )