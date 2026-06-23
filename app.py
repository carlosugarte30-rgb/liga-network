import flet as ft
import time
import threading

def main(page: ft.Page):
    page.title = "LIGA NETWORK - Multiplataforma"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window_width = 450
    page.window_height = 650
    page.window_resizable = False

    # Estado seguro de la aplicacion
    estado = {"minando": False, "balance": 0.0}

    # Elementos de la interfaz
    input_nombre = ft.TextField(
        label="Nombre del Minero / Alias",
        hint_text="Ej: CharlyLinux",
        width=300,
        border_color="bluegrey"
    )

    def cambiar_color_panel(e):
        panel_balance.bgcolor = dropdown_color.value.lower()
        page.update()

    dropdown_color = ft.Dropdown(
        label="Color del Panel Central",
        width=300,
        border_color="bluegrey",
        value="bluegrey",
        on_change=cambiar_color_panel,
        options=[
            ft.dropdown.Option("bluegrey", "Gris Oscuro"),
            ft.dropdown.Option("indigo", "Azul Indigo"),
            ft.dropdown.Option("purple", "Lila Hacker"),
        ]
    )

    titulo = ft.Text("LIGA NETWORK", size=32, weight=ft.FontWeight.BOLD, color="green")
    miner_text = ft.Text("Miner: Anonimo", size=14, color="white", weight=ft.FontWeight.BOLD)
    balance_text = ft.Text("0.00 LC", size=48, weight=ft.FontWeight.BOLD, color="white")
    status_text = ft.Text("Nodo listo para el despliegue global.", size=14, color="bluegrey")
    texto_boton = ft.Text("INICIAR MINADO DEMOCRATICO", color="white", weight=ft.FontWeight.BOLD)

    # El nucleo del minero infinito (Corre en un hilo secundario)
    def bucle_minado_infinito():
        while estado["minando"]:
            time.sleep(0.8) # Simula el tiempo de computo de un bloque SHA-256
            if not estado["minando"]:
                break
            estado["balance"] += 0.25 # Suma Liga Coins continuamente
            balance_text.value = f"{estado['balance']:.2f} LC"
            page.update() # Actualiza la pantalla desde el hilo secundario

    # Manejador del boton
    def controlar_click(e):
        if not estado["minando"]:
            # Activar proceso
            nombre_validado = input_nombre.value.strip() if input_nombre.value else "Minero_Anonimo"
            
            input_nombre.disabled = True
            dropdown_color.disabled = True
            estado["minando"] = True
            
            texto_boton.value = "DETENER MINADO"
            btn_personalizado.bgcolor = "red"
            miner_text.value = f"Miner: {nombre_validado}"
            status_text.value = "Minando bloques infinitos en segundo plano..."
            status_text.color = "green"
            page.update()

            # TRUCO MAESTRO: Despachamos el bucle infinito a un hilo aparte
            hilo_minero = threading.Thread(target=bucle_minado_infinito, daemon=True)
            hilo_minero.start()
        else:
            # Apagar proceso
            estado["minando"] = False
            input_nombre.disabled = False
            dropdown_color.disabled = False
            
            texto_boton.value = "INICIAR MINADO DEMOCRATICO"
            btn_personalizado.bgcolor = "green"
            status_text.value = "Mineria detenida con exito. Saldo guardado."
            status_text.color = "bluegrey"
            page.update()

    btn_personalizado = ft.Container(
        content=texto_boton,
        alignment=ft.alignment.center,
        bgcolor="green",
        width=300,
        height=50,
        border_radius=10,
        on_click=controlar_click
    )

    panel_balance = ft.Container(
        content=ft.Column(
            [
                miner_text,
                ft.Text("BALANCE ACUMULADO", size=11, color="green", weight=ft.FontWeight.BOLD),
                balance_text
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=15,
        bgcolor="bluegrey",
        border_radius=15,
        width=350,
        alignment=ft.alignment.center
    )

    page.add(
        titulo,
        ft.Text("Edicion Multiplataforma PC/Celular", size=12, italic=True, color="bluegrey"),
        ft.Divider(height=10, color="transparent"),
        input_nombre,
        dropdown_color,
        ft.Divider(height=10, color="transparent"),
        panel_balance,
        btn_personalizado,
        ft.Divider(height=15, color="transparent"),
        status_text
    )

if __name__ == "__main__":
    ft.app(target=main)
