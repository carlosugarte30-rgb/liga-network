import time
import hashlib
import random
import socket
import threading
from modules.hardware_detector import evaluar_dispositivo
from modules.billetera import gestionar_llaves_billetera

# Función para que el nodo "escuche" a otros nodos de la red global
def escuchar_red():
    try:
        servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        servidor.bind(('0.0.0.0', 9999))
        servidor.listen(5)
        while True:
            conexion, direccion = servidor.accept()
            datos = conexion.recv(1024).decode('utf-8')
            if datos:
                print(f"\n📢 [RED GLOBAL] Mensaje recibido desde {direccion}: {datos}\n", flush=True)
            conexion.close()
    except Exception:
        pass

# Función para avisarle a otro nodo que minamos un bloque
def notificar_bloque_a_la_red(ip_destino, mensaje):
    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.settimeout(2)
        cliente.connect((ip_destino, 9999))
        cliente.send(mensaje.encode('utf-8'))
        cliente.close()
    except Exception:
        pass

def iniciar_nodo_liga(usuario):
    info_nodo = evaluar_dispositivo()
    print(f"\n[SISTEMA] Bienvenido, {usuario}. Nodo detectado correctamente.")
    print(f"[SISTEMA] Tu dispositivo califica para el protocolo democrático.")
    time.sleep(1)

    # CAPA DE SEGURIDAD: Activamos y validamos las llaves de la billetera
    gestionar_llaves_billetera()
    # Cargamos de forma simulada el hash abreviado de tu llave pública como tu dirección criptográfica
    with open("clave_publica.pem", "r") as f:
        lineas = f.readlines()
        # Tomamos una parte limpia de la llave para armar una dirección corta (ej: LIGA_a1b2c3...)
        llave_sucia = "".join([l.strip() for l in lineas if "PUBLIC KEY" not in l])
        direccion_billetera = f"LIGA_{hashlib.sha256(llave_sucia.encode()).hexdigest()[:12]}"
    
    print(f"🔑 [BILLETERA] Dirección de destino segura generada: {direccion_billetera}")
    time.sleep(1)

    # Encendemos la antena de red en segundo plano
    antena = threading.Thread(target=escuchar_red, daemon=True)
    antena.start()
    print("[SISTEMA] Antena P2P encendida. Listo para conectar con la red global.")

    recompensa_bloque_total = 10.0
    saldo_minero = 0.0
    saldo_carlos_founder = 0.0
    bloque_actual = 1

    print("=" * 50, flush=True)
    print("  INICIANDO EMISIÓN DEMOCRÁTICA CON BLINDAJE CRIPTOGRÁFICO")
    print("=" * 50, flush=True)

    dificultad = "00" 

    try:
        while True:
            print(f"\n[Bloque #{bloque_actual}] Minando... Buscando hash válido...", flush=True)
            nonce = random.randint(0, 99999999)
            
            for _ in range(5000): 
                datos = f"bloque_{bloque_actual}_{nonce}_{direccion_billetera}".encode()
                hash_resultado = hashlib.sha256(datos).hexdigest()
                if hash_resultado.startswith(dificultad):
                    break
                nonce += 1
            
            time.sleep(2) 
            
            pago_minero = recompensa_bloque_total * 0.90
            pago_fundador = recompensa_bloque_total * 0.10

            saldo_minero += pago_minero
            saldo_carlos_founder += pago_fundador

            print(f"✨ ¡BLOQUE #{bloque_actual} MINADO CON ÉXITO!")
            print(f"  -> Hash: {hash_resultado}")
            print(f"  -> Recompensa enviada a: {direccion_billetera} (+{pago_minero} LC)")
            print(f"  -> Fondo Carlos Ugarte (Creador): +{pago_fundador} Liga Coins")
            print(f"  -> Saldo Acumulado en este Nodo: {saldo_minero} Liga Coins")
            print("-" * 50, flush=True)

            bloque_actual += 1

    except KeyboardInterrupt:
        print("\n\n[-] Nodo detenido de forma segura.")
        print(f"[!] Resumen de sesión para {usuario}:")
        print(f"    Billetera auditada: {direccion_billetera}")
        print(f"    Saldo acumulado en tu dispositivo: {saldo_minero} Liga Coins")
        print(f"    Comisiones enviadas a la cuenta del Creador: {saldo_carlos_founder} Liga Coins")
        print("=== ¡Prototipo cerrado correctamente! ===")

if __name__ == "__main__":
    iniciar_nodo_liga(usuario="Carlos Ugarte (charlylinux)")
