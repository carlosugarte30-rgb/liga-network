import time
from modules.hardware_detector import evaluar_dispositivo

def iniciar_nodo_liga(usuario):
    info_nodo = evaluar_dispositivo()
    print(f"\n[SISTEMA] Bienvenido, {usuario}. Nodo verificado.")
    print(f"[SISTEMA] Tu dispositivo califica para: {info_nodo['division']}\n", flush=True)
    time.sleep(1)

    recompensa_bloque_total = 10.0
    saldo_minero = 0.0
    saldo_carlos_founder = 0.0
    bloque_actual = 1

    print("=" * 50, flush=True)
    print("  INICIANDO EMISIÓN DEMOCRÁTICA DE LIGACOIN  ", flush=True)
    print("=" * 50, flush=True)

    try:
        while True:
            time.sleep(3) # Pausa segura para cuidar tu bateria

            # Ley Carlos Ugarte: 90% para el nodo comun, 10% para el creador
            pago_minero = recompensa_bloque_total * 0.90
            pago_fundador = recompensa_bloque_total * 0.10

            saldo_minero += pago_minero
            saldo_carlos_founder += pago_fundador

            print(f"[Bloque #{bloque_actual}] ¡Bloque verificado con exito!", flush=True)
            print(f"  -> Tu Recompensa: +{pago_minero:.2f} LC", flush=True)
            print(f"  -> Fondo Carlos Ugarte (Creador): +{pago_fundador:.2f} LC", flush=True)
            print(f"  -> Saldo Nodo: {saldo_minero:.2f} LC | Fondo Global: {saldo_carlos_founder:.2f} LC", flush=True)
            print("-" * 50, flush=True)

            bloque_actual += 1

    except KeyboardInterrupt:
        print("\n\n[-] Nodo detenido de forma segura.")
        print(f"[!] Resumen de sesion para {usuario}:")
        print(f"    Saldo acumulado en tu dispositivo: {saldo_minero:.2f} LC")
        print(f"    Comisiones enviadas a la cuenta de Carlos: {saldo_carlos_founder:.2f} LC")
        print("=== ¡Prototipo cerrado correctamente! ===")

if __name__ == "__main__":
    iniciar_nodo_liga(usuario="Carlos Ugarte (dsroy)")
