# placeholder home module for flet app
import flet as ft

def main(page: ft.Page):
    page.title = "Inicio"
    page.add(ft.Text("Bienvenido a la aplicación"))

if __name__ == "__main__":
    ft.app(target=main)
