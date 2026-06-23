import flet as ft
import time
import threading
<<<<<<< HEAD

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
=======
import hashlib
import random
import json
import os

# Nombre del archivo que funcionará como bóveda local
ARCHIVO_BILLETERA = "wallet.json"

def cargar_billetera():
    # Si el archivo existe, leemos el saldo guardado
    if os.path.exists(ARCHIVO_BILLETERA):
        with open(ARCHIVO_BILLETERA, "r") as f:
            return json.load(f)
    # Si es un usuario nuevo, arranca en cero
    return {"balance": 0.0, "bloques": 0}

def guardar_billetera(datos):
    # Escribimos el saldo actualizado en el disco duro
    with open(ARCHIVO_BILLETERA, "w") as f:
        json.dump(datos, f)

def main(page: ft.Page):
    page.title = "LIGA NETWORK - Edición Global"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 30
    page.window_width = 450
    page.window_height = 750
    page.window_resizable = False
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Cargamos el estado desde el disco duro en vez de arrancar de cero
    datos_guardados = cargar_billetera()
    estado = {
        "minando": False, 
        "balance": datos_guardados["balance"], 
        "bloques": datos_guardados["bloques"]
    }

    titulo = ft.Text("LIGA NETWORK", size=38, weight=ft.FontWeight.W_900, color=ft.colors.GREEN_ACCENT_400, text_align=ft.TextAlign.CENTER)
    subtitulo = ft.Text("Democratizando la minería P2P", size=14, color=ft.colors.WHITE70, italic=True)

    input_nombre = ft.TextField(
        label="¿Cuál es tu alias?",
        prefix_icon=ft.icons.PERSON,
        border_radius=20,
        filled=True,
        bgcolor=ft.colors.with_opacity(0.1, ft.colors.WHITE),
        border_color=ft.colors.TRANSPARENT,
        width=320
    )

    # Mostramos el balance real cargado desde el archivo
    balance_text = ft.Text(f"{estado['balance']:.2f}", size=56, weight=ft.FontWeight.BOLD, color=ft.colors.WHITE)
    moneda_text = ft.Text("LIGA COINS", size=14, weight=ft.FontWeight.BOLD, color=ft.colors.GREEN_ACCENT_700)
    hash_text = ft.Text("Billetera local conectada. Listo.", size=12, color=ft.colors.WHITE54, font_family="monospace")
    bloques_text = ft.Text(f"BLOQUES: {estado['bloques']}", size=12, weight=ft.FontWeight.BOLD, color=ft.colors.WHITE70)
    
    anillo_minado = ft.ProgressRing(width=20, height=20, stroke_width=3, color=ft.colors.GREEN_ACCENT_400, visible=False)
>>>>>>> f7013ab (Primer lanzamiento oficial de Liga Network: Version ejecutable)

    panel_balance = ft.Container(
        content=ft.Column(
            [
<<<<<<< HEAD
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
=======
                ft.Row([anillo_minado, bloques_text], alignment=ft.MainAxisAlignment.CENTER),
                balance_text,
                moneda_text,
                ft.Divider(color=ft.colors.WHITE24),
                hash_text
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=5
        ),
        padding=30,
        border_radius=25,
        width=350,
        gradient=ft.LinearGradient(begin=ft.alignment.top_left, end=ft.alignment.bottom_right, colors=[ft.colors.BLUE_GREY_900, ft.colors.BLACK87]),
        border=ft.border.all(1, ft.colors.WHITE10),
        shadow=ft.BoxShadow(spread_radius=1, blur_radius=15, color=ft.colors.GREEN_ACCENT_700)
    )

    icono_boton = ft.Icon(ft.icons.ROCKET_LAUNCH, color=ft.colors.WHITE)
    texto_boton = ft.Text("INICIAR NODO", size=16, color=ft.colors.WHITE, weight=ft.FontWeight.BOLD)

    def bucle_minado_real():
        nonce = 0
        while estado["minando"]:
            datos = f"bloque_{estado['bloques']}_{nonce}_{random.randint(0, 100000)}".encode()
            hash_calculado = hashlib.sha256(datos).hexdigest()
            hash_text.value = f"Hash: {hash_calculado[:24]}..."
            
            if nonce % 15 == 0 and nonce > 0:
                estado["balance"] += 0.50
                estado["bloques"] += 1
                balance_text.value = f"{estado['balance']:.2f}"
                bloques_text.value = f"BLOQUES: {estado['bloques']}"
                
                # Guardamos en el disco duro cada vez que se resuelve un bloque
                guardar_billetera({"balance": estado["balance"], "bloques": estado["bloques"]})
            
            nonce += 1
            page.update()
            time.sleep(0.08)

    def controlar_click(e):
        if not estado["minando"]:
            input_nombre.disabled = True
            estado["minando"] = True
            texto_boton.value = "DETENER NODO"
            icono_boton.name = ft.icons.STOP_CIRCLE
            btn_personalizado.gradient = ft.LinearGradient(colors=[ft.colors.RED_700, ft.colors.RED_900])
            btn_personalizado.shadow = ft.BoxShadow(blur_radius=15, color=ft.colors.RED_ACCENT_400)
            anillo_minado.visible = True
            page.update()

            threading.Thread(target=bucle_minado_real, daemon=True).start()
        else:
            estado["minando"] = False
            input_nombre.disabled = False
            hash_text.value = "Nodo pausado. Billetera resguardada."
            texto_boton.value = "INICIAR NODO"
            icono_boton.name = ft.icons.ROCKET_LAUNCH
            btn_personalizado.gradient = ft.LinearGradient(colors=[ft.colors.GREEN_600, ft.colors.GREEN_800])
            btn_personalizado.shadow = ft.BoxShadow(blur_radius=15, color=ft.colors.GREEN_ACCENT_400)
            anillo_minado.visible = False
            page.update()

    btn_personalizado = ft.Container(
        content=ft.Row([icono_boton, texto_boton], alignment=ft.MainAxisAlignment.CENTER),
        alignment=ft.alignment.center,
        width=320,
        height=60,
        border_radius=30,
        gradient=ft.LinearGradient(colors=[ft.colors.GREEN_600, ft.colors.GREEN_800]),
        shadow=ft.BoxShadow(spread_radius=1, blur_radius=15, color=ft.colors.GREEN_ACCENT_400),
        on_click=controlar_click,
        animate=ft.animation.Animation(300, ft.AnimationCurve.EASE_IN_OUT)
    )

    page.add(
        ft.Column(
            [
                titulo, subtitulo, ft.Container(height=20),
                input_nombre, ft.Container(height=10),
                panel_balance, ft.Container(height=30),
                btn_personalizado,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

if __name__ == "__main__":
    ft.app(target=main)
>>>>>>> f7013ab (Primer lanzamiento oficial de Liga Network: Version ejecutable)
