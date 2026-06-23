import os
import platform

def evaluar_dispositivo():
    es_termux = "com.termux" in os.environ.get("PREFIX", "")
    sistema = platform.system().lower()
    
    if es_termux or "android" in sistema:
        division = "CATEGORIA PLUMA (Celular de Carlos Ugarte)"
        limite_hilos = 1
        factor_recompensa = 1.0
    else:
        division = "CATEGORIA MEDIA (Laptop / PC)"
        limite_hilos = 2
        factor_recompensa = 1.0

    return {
        "division": division,
        "max_threads": limite_hilos,
        "reward_multiplier": factor_recompensa,
        "plataforma": platform.machine()
    }
