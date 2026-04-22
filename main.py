import flet as ft
from app.views.mostrar_productos import products_view

def main(page: ft.Page):
    page.title = "Aplicación NearBuy"
    page.scroll = ft.ScrollMode.ADAPTIVE
    
    # Agregamos la vista centrada
    page.add(products_view(page))

if __name__ == "__main__":
    # Según tu warning, usa run() o simplemente ft.app(main)
    ft.app(main)
#uvicorn app.main:app --reload
#python main.py