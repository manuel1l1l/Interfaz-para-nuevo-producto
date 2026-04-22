import flet as ft
from typing import Any
import asyncio  
from app.views.nuevo_editar import formulario_nuevo_editar_producto
from app.components.popup import show_popup, show_snackbar
# IMPORTANTE: delete_product agregado a los imports
from app.services.transacciones_api_productos import list_products, update_product, create_product, delete_product, ApiError 
from app.styles.estilos import Colors, Card

def products_view(page: ft.Page) -> ft.Control:
    rows_data: list[dict[str, Any]] = []
    total_text = ft.Text("Total de productos: 0", color="white", weight="bold", size=18)

    # --- PASO 2: Funciones para borrar (La lógica que pediste) ---
    async def borrar_producto(p: dict[str, Any]):
        try:
            # Se ejecuta en hilo separado para no trabar la interfaz
            await asyncio.to_thread(delete_product, p["id"])
            await show_snackbar(page, "Éxito", "Producto eliminado", bgcolor=ft.Colors.SUCCESS)
            await actualizar_data() # Refrescamos la tabla tras borrar
        except Exception as ex:
            await show_snackbar(page, "Error", f"No se pudo borrar: {str(ex)}", bgcolor=ft.Colors.DANGER)

    def inicio_borrar_producto(p: dict[str, Any]):
        # Lanzamos la tarea asíncrona
        page.run_task(lambda: borrar_producto(p))

    # --- Función para editar ---
    def inicio_editar_producto(p: dict[str, Any]):
        async def editar_producto(data: dict):
            try:
                await asyncio.to_thread(update_product, p["id"], data) 
                await show_snackbar(page, "Éxito", "Producto actualizado", bgcolor=ft.Colors.SUCCESS)
                await actualizar_data() 
            except Exception as ex:
                await show_snackbar(page, "Error", str(ex), bgcolor=ft.Colors.DANGER)

        dlg, open_modal, close_modal = formulario_nuevo_editar_producto(page, on_submit=editar_producto, initial=p)
        open_modal()

    # --- Estructura de la Tabla ---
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
        try:
            data_res = await asyncio.to_thread(list_products)
            items = data_res if isinstance(data_res, list) else data_res.get("items", [])
            total_text.value = f"Total de productos: {len(items)}"
            
            nuevas_filas = []
            for p in items:
                nuevas_filas.append(
                    ft.DataRow(
                        cells=[
                            ft.DataCell(ft.Text(p.get("name") or p.get("nombre", "N/A"), color="white")),
                            ft.DataCell(ft.Text(str(p.get("quantity") or p.get("cantidad", "0")), color="white")),
                            ft.DataCell(ft.Text(p.get("ingreso_date") or p.get("fecha_de_ingreso", "N/A"), color="white")),
                            ft.DataCell(ft.Text(str(p.get("min_stock") or p.get("existencias_minimas", "0")), color="white")),
                            ft.DataCell(ft.Text(str(p.get("max_stock") or p.get("stock_maximo", "0")), color="white")),
                            ft.DataCell(
                                ft.Row(
                                    controls=[
                                        ft.IconButton(
                                            icon=ft.Icons.EDIT, 
                                            icon_color="white",
                                            tooltip="Editar",
                                            on_click=lambda e, p=p: inicio_editar_producto(p)
                                        ),
                                        # --- PASO 1: El botón de borrar (Ya no está comentado) ---
                                        ft.IconButton(
                                            icon=ft.Icons.DELETE,
                                            icon_color="white",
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
            print(f"Error en tabla: {ex}")

    def inicio_nuevo_producto(_e):
        async def crear_nuevo_producto(data: dict):
            try:
                await asyncio.to_thread(create_product, data)
                await show_snackbar(page, "Éxito", "Producto creado", bgcolor=ft.Colors.SUCCESS)
                await actualizar_data()
            except Exception as ex:
                await show_popup(page, "Error", str(ex))

        dlg, open_, close = formulario_nuevo_editar_producto(page, on_submit=crear_nuevo_producto, initial=None)
        open_()

    btn_nuevo = ft.ElevatedButton(
        "Nuevo Registro",
        icon=ft.Icons.ADD,
        on_click=inicio_nuevo_producto,
        style=ft.ButtonStyle(color=ft.Colors.BLUE_700, bgcolor=ft.Colors.WHITE)
    )

    page.run_task(actualizar_data)

    return ft.Container(
        expand=True,
        gradient=ft.LinearGradient(
            begin=ft.alignment.top_center,
            end=ft.alignment.bottom_center,
            colors=[ft.Colors.BLUE_400, ft.Colors.BLUE_700],
        ),
        padding=20,
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            scroll=ft.ScrollMode.AUTO,
            controls=[
                btn_nuevo,
                ft.VerticalDivider(height=10),
                total_text,
                ft.Container(content=tabla, padding=10, border_radius=15)
            ]
        )
    )