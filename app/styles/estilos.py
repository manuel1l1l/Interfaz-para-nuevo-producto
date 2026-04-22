import flet as ft









class Colors:
    PRIMARY = "#2196F3"
    SECONDARY = "#03A9F4"
    BG = "#F5F5F5"
    ACCENT = "#FF4081"
    TEXT_MAIN = "#212121"
    WHITE = "#FFFFFF"
    DANGER = "#D32F2F"
    SUCCESS = "#388E3C"
    NEARBUY_BLUE = "#6B72F9" # El color de tu tarjeta
class Buttons:
    """Estilos requeridos por popup.py"""
    BUTTON_PRIMARY = ft.ButtonStyle(
        color=Colors.WHITE,
        bgcolor=Colors.PRIMARY,
        shape=ft.RoundedRectangleBorder(radius=8),
    )
    BUTTON_DANGER = ft.ButtonStyle(
        color=Colors.WHITE,
        bgcolor=Colors.DANGER,
        shape=ft.RoundedRectangleBorder(radius=8),
    )
class Textos_estilos:
    H4 = ft.TextStyle(size=16, weight=ft.FontWeight.BOLD, color="#212121")
    BODY = ft.TextStyle(size=14, color="#212121")

class Card:
    # Definimos la tarjeta como un diccionario para usarlo con **
    tarjeta = {
        "padding": 40,
        "border_radius": 20,
        "bgcolor": Colors.NEARBUY_BLUE,
        "shadow": ft.BoxShadow(blur_radius=15, color="black26"),
        "width": 1100, # Un poco más ancha para que respire la tabla
    }