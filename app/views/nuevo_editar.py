import flet as ft
from app.components.popup import show_popup, close_popup

def formulario_nuevo_editar_producto(page: ft.Page, on_submit, initial: dict | None = None):
    initial = initial or {}
    titulo_texto = "Editar producto" if initial.get("id") else "Nuevo producto"
    titulo = ft.Text(titulo_texto, weight="bold", size=20)

    # Campos de texto
    name = ft.TextField(label="Nombre", value=initial.get("name") or initial.get("nombre", ""))
    quantity = ft.TextField(label="Cantidad", value=str(initial.get("quantity") or initial.get("cantidad", 0)))
    ingreso_date = ft.TextField(label="Ingreso (YYYY-MM-DD)", value=initial.get("ingreso_date") or initial.get("fecha_de_ingreso", ""))
    min_stock = ft.TextField(label="Stock mínimo", value=str(initial.get("min_stock") or initial.get("existencias_minimas", 0)))
    max_stock = ft.TextField(label="Stock máximo", value=str(initial.get("max_stock") or initial.get("stock_maximo", 0)))

    # --- FUNCIÓN PARA CERRAR ---
    def close(e=None):
        dlg.open = False # Cambiamos el estado a cerrado
        page.update()    # Refrescamos para que desaparezca

    async def save(_e):
        if not name.value.strip():
            await show_popup(page, "Validación", "El nombre es obligatorio.")
            return
        try:
            data = {
                "name": name.value.strip(),
                "quantity": int(quantity.value),
                "ingreso_date": ingreso_date.value.strip(),
                "min_stock": int(min_stock.value),
                "max_stock": int(max_stock.value),
            }
            # Se ejecuta el guardado en el backend
            await on_submit(data)
            
            # --- CLAVE: Cerramos la ventana después de guardar con éxito ---
            close()
            
        except ValueError:
            await show_popup(page, "Validación", "Revisa que los números sean enteros.")
        except Exception as ex:
            await show_popup(page, "Error de API", str(ex))

    btn_cancelar = ft.TextButton("Cancelar", on_click=close) # Asignamos la función close
    btn_guardar = ft.ElevatedButton(
        "Guardar", 
        color="white", 
        bgcolor=ft.Colors.BLUE_700,
        on_click=lambda e: page.run_task(save, e)
    )

    dlg = ft.AlertDialog(
        modal=True,
        title=titulo,
        content=ft.Container(
            width=400,
            content=ft.Column(
                tight=True,
                controls=[name, quantity, ingreso_date, min_stock, max_stock],
            ),
        ),
        actions=[btn_cancelar, btn_guardar],
        actions_alignment=ft.MainAxisAlignment.END,
    )

    def open_():
        page.overlay.append(dlg)
        dlg.open = True
        page.update()

    return dlg, open_, close