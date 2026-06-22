import time
import hashlib
import random
from modules.hardware_detector import evaluar_dispositivo

def iniciar_nodo_liga(usuario):
    info_nodo = evaluar_dispositivo()
    print(f"\n[SISTEMA] Bienvenido, {usuario}. Nodo detectado correctamente.")
    print(f"[SISTEMA] Tu dispositivo califica para el protocolo democrático.")
    time.sleep(1)

    recompensa_bloque_total = 10.0
    saldo_minero = 0.0
    saldo_carlos_founder = 0.0
    bloque_actual = 1

    print("=" * 50, flush=True)
    print("  INICIANDO EMISIÓN DEMOCRÁTICA DE LIGA COIN")
    print("=" * 50, flush=True)

    dificultad = "00" 

    try:
        while True:
            print(f"\n[Bloque #{bloque_actual}] Minando... Buscando hash válido...", flush=True)
            nonce = random.randint(0, 99999999)
            
            for _ in range(5000): 
                datos = f"bloque_{bloque_actual}_{nonce}".encode()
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
            print(f"  -> Tu Recompensa: +{pago_minero} Liga Coins")
            print(f"  -> Fondo Carlos Ugarte (Creador): +{pago_fundador} Liga Coins")
            print(f"  -> Saldo Acumulado en este Nodo: {saldo_minero} Liga Coins")
            print("-" * 50, flush=True)

            bloque_actual += 1

    except KeyboardInterrupt:
        print("\n\n[-] Nodo detenido de forma segura.")
        print(f"[!] Resumen de sesión para {usuario}:")
        print(f"    Saldo acumulado en tu dispositivo: {saldo_minero} Liga Coins")
        print(f"    Comisiones enviadas a la cuenta de Carlos: {saldo_carlos_founder} Liga Coins")
        print("=== ¡Prototipo cerrado correctamente! ===")

if __name__ == "__main__":
    iniciar_nodo_liga(usuario="Carlos Ugarte (dsroy)")
