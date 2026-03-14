# Investigar que es y como se usa el modelo Vista-Controlador en Flet
import flet as ft

def main(page: ft.Page):
    page.title = "Registro e Inicio de Sesion"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    nombre = ft.TextField(
        label="Nombre de Usuario",
        icon=ft.Icons.PERSON
    )
    
    email = ft.TextField(
        label="Correo Electronico",
        icon=ft.Icons.EMAIL
    )
    
    passw = ft.TextField(
        label="Contraseña",
        password=True,
        can_reveal_password=True,
        icon=ft.Icons.PASSWORD
    )
    
    cPassw = ft.TextField(
        label="Confirmar contraseña",
        password=True,
        can_reveal_password=True,
        icon=ft.Icons.PASSWORD
    )
    
    def submit(e):
        if email.value != "" and passw.value != "":
            page.clean()
            page.add(inicio)
    
    btnSubmit = ft.Button(
        content=ft.Text(value="Submit", color=ft.Colors.WHITE),
        bgcolor=ft.Colors.BLUE,
        margin=ft.Margin(top=25),
        on_click=lambda e: submit(e)
    )

    textBtn= ft.TextButton(
        content="Text Button"
    )
    
    nav = ft.NavigationBar(
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.CIRCLE, label="Item 1"),
            ft.NavigationBarDestination(icon=ft.Icons.SQUARE, label="Item 2"),
            ft.NavigationBarDestination(icon=ft.Icons.HEXAGON, label="Item 3"),
        ]
    )
    
    inicio_sesion = ft.Column(
        controls=[
            ft.Text(
                value="Inicio de Sesion",
                weight=ft.FontWeight.BOLD,
                size=25,
                margin=ft.Margin(bottom=25)
            ),
            email,
            passw,
            btnSubmit,
            textBtn
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER
    )
    
    inicio = ft.Column(
        controls=[
            ft.Text(
                value="Pagina de Inicio",
                weight=ft.FontWeight.BOLD,
                size=25,
                bgcolor=ft.Colors.BLACK,
                margin=ft.Margin(top=50, bottom=50)
            ),
            ft.Text(
                value="Bienvenido",
                weight=ft.FontWeight.BOLD,
                size=25,
                margin=ft.Margin(top=150, bottom=150)
            ),
            nav
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER
    )
    
    registro = ft.Column(
        controls=[
            ft.Text(
                value="Registrate",
                weight=ft.FontWeight.BOLD,
                size=25,
                margin=ft.Margin(bottom=25)
            ),
            nombre,
            email,
            passw,
            cPassw,
            textBtn
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER
    )
    
    page.add(inicio_sesion)

ft.run(main)
