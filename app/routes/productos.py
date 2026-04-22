from fastapi import APIRouter, Query, Path
from uuid import UUID
from app.models.producto import ProductCreate, ProductUpdate, productOut, ProductList
from app.services.productos_service import (
    list_products, get_product, create_product, update_product, delete_product
)

router = APIRouter(prefix="/productos")

@router.get("/", name="list_productos")
def api_list_productos(
    limit: int = Query(default=100, ge=1, le=200),
    offset: int = Query(default=0, ge=0)
):
    return list_products(limit=limit, offset=offset)

@router.get("/{product_id}", response_model=productOut, name="obtener_producto")
def api_get_producto(
    product_id: UUID = Path(...)
):
    # Asumimos que get_product devuelve {"item": ...}
    result = get_product(product_id=product_id)
    return result["item"]

@router.post("/", response_model=productOut, name="crear_producto")
def api_create_producto(body: ProductCreate):
    result = create_product(body.model_dump())
    return result["item"]

@router.put("/{product_id}", response_model=productOut, name="actualizar_producto")
def api_update_producto(product_id: UUID, body: ProductUpdate):
    # exclude_none=True evita que campos no enviados se sobreescriban con null en la DB
    result = update_product(product_id, body.model_dump(exclude_none=True))
    return result["item"]

@router.delete("/{product_id}", name="eliminar_producto")
def api_delete_producto(product_id: UUID):
    return delete_product(product_id)