import flet as ft
from typing import Any
import asyncio
# PASO 1: Imports necesarios (Ventana, Popups y Servicios)
from app.views.nuevo_editar import formulario_nuevo_editar_producto 
from app.components.popup import show_popup, show_snackbar
from app.services.transacciones_api_productos import list_products, update_product, create_product, delete_product, ApiError 
from app.styles.estilos import Colors, Card

def products_view(page: ft.Page) -> ft.Control:

    ########### PASO 3: Función Nuevo Producto (Basado en tu imagen) ###########
    def inicio_nuevo_producto(_e):
        async def crear_nuevo_producto(data: dict):
            try:
                # Usamos to_thread porque el servicio es síncrono
                await asyncio.to_thread(create_product, data)
                await show_snackbar(page, "Éxito", "Producto creado correctamente.", bgcolor="green")
                await actualizar_data()
            except Exception as ex:
                await show_snackbar(page, "Error", f"No se pudo crear: {str(ex)}", bgcolor="red")
        
        # initial=None porque es un registro nuevo
        dlg, open_, close = formulario_nuevo_editar_producto(page, on_submit=crear_nuevo_producto, initial=None)
        open_()

    ########### Función Editar Producto (ASEGURADA) ###########
    def inicio_editar_producto(p: dict[str, Any]):
        async def editar_producto(data: dict):
            try:
                await asyncio.to_thread(update_product, p["id"], data) 
                await show_snackbar(page, "Éxito", "Producto actualizado", bgcolor="green")
                await actualizar_data() 
            except Exception as ex:
                await show_snackbar(page, "Error", str(ex), bgcolor="red")

        # initial=p para que el formulario se llene con los datos actuales
        dlg, open_modal, close_modal = formulario_nuevo_editar_producto(page, on_submit=editar_producto, initial=p)
        open_modal()

    ########### Función Borrar Producto ###########
    async def borrar_producto(p: dict[str, Any]):
        try:
            await asyncio.to_thread(delete_product, p["id"])
            await show_snackbar(page, "Éxito", "Producto eliminado", bgcolor="green")
            await actualizar_data()
        except Exception as ex:
            await show_snackbar(page, "Error", str(ex), bgcolor="red")

    def inicio_borrar_producto(p: dict[str, Any]):
        async def tarea():
            await borrar_producto(p)
        page.run_task(tarea)

    # Botón para la parte superior
    btn_nuevo = ft.ElevatedButton(
        "Nuevo Registro", 
        icon=ft.Icons.ADD, 
        on_click=inicio_nuevo_producto,
        style=ft.ButtonStyle(color=ft.Colors.BLUE_700, bgcolor="white")
    )

    # PASO 2: Definición de variables de datos
    rows_data: list[dict[str, Any]] = []
    total_text = ft.Text("Total de productos: (cargando...)", color="white", weight="bold", size=18)

    # Configuración de la Tabla
    tabla = ft.DataTable(
        columns=[
            ft.DataColumn(label=ft.Text("Nombre", color="black", weight="bold")),
            ft.DataColumn(label=ft.Text("Cantidad", color="black", weight="bold")),
            ft.DataColumn(label=ft.Text("Ingreso", color="black", weight="bold")),
            ft.DataColumn(label=ft.Text("Min", color="black", weight="bold")),
            ft.DataColumn(label=ft.Text("Max", color="black", weight="bold")),
            ft.DataColumn(label=ft.Text("Acciones", color="black", weight="bold")),
        ],
        rows=[],
        width=1000,
        heading_row_color="white",
        divider_thickness=1,
    )

    async def actualizar_data():
        nonlocal rows_data
        try:
            data_res = await asyncio.to_thread(list_products)
            items = data_res if isinstance(data_res, list) else data_res.get("items", [])
            total_text.value = f"Total de productos: {len(items)}"
            
            nuevas_filas = []
            for p in items:
                nuevas_filas.append(
                    ft.DataRow(
                        cells=[
                            ft.DataCell(ft.Text(p.get("name") or "N/A", color="white")),
                            ft.DataCell(ft.Text(str(p.get("quantity") or "0"), color="white")),
                            ft.DataCell(ft.Text(p.get("ingreso_date") or "N/A", color="white")),
                            ft.DataCell(ft.Text(str(p.get("min_stock") or "0"), color="white")),
                            ft.DataCell(ft.Text(str(p.get("max_stock") or "0"), color="white")),
                            ft.DataCell(
                                ft.Row(
                                    controls=[
                                        # BOTÓN EDITAR
                                        ft.IconButton(
                                            icon=ft.Icons.EDIT, 
                                            icon_color="white",
                                            tooltip="Editar", 
                                            on_click=lambda e, p=p: inicio_editar_producto(p)
                                        ),
                                        # BOTÓN BORRAR
                                        ft.IconButton(
                                            icon=ft.Icons.DELETE,
                                            icon_color="red700",
                                            tooltip="Borrar",
                                            on_click=lambda e, p=p: inicio_borrar_producto(p)
                                        ),
                                    ]
                                )
                            ),
                        ]
                    )
                )
            tabla.rows = nuevas_filas
            page.update()
        except Exception as ex:
            print(f"Error: {ex}")

    # Ejecuta la carga inicial
    page.run_task(actualizar_data)

    # PASO 4: Layout final con btn_nuevo incluido
    contenido = ft.Column(
        spacing=30,
        horizontal_alignment="center",
        scroll=ft.ScrollMode.AUTO,
        controls=[
            btn_nuevo,      # Botón de nuevo registro
            total_text,     # Contador
            ft.Container(content=tabla, padding=10) # Tabla de datos
        ]
    )

    tarjeta = ft.Container(content=contenido, **Card.tarjeta)

    return ft.Column(
        controls=[tarjeta],
        alignment="center",            
        horizontal_alignment="center", 
        expand=True                    
    )