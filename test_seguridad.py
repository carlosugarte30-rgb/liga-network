import os
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives import serialization
from modules.billetera import gestionar_llaves_billetera
from modules.validador import verificar_firma_bloque

print("--- SIMULACRO DE AUDITORIA CRIPTOGRAFICA ---")

# 1. Aseguramos que existan las llaves en la PC
gestionar_llaves_billetera()

# 2. Cargamos la llave privada para FIRMAR el bloque legitimo
with open("clave_privada.pem", "rb") as f:
    llave_privada = serialization.load_pem_private_key(f.read(), password=None)

# Creamos un bloque de datos real
datos_originales = "Bloque#1 - Miner: LIGA_Charly - Amount: 10 LC"

# Firmamos digitalmente los datos originales usando RSA y SHA-256
firma = llave_privada.sign(
    datos_originales.encode('utf-8'),
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)
firma_hex = firma.hex()

print("\n[STEP 1] Bloque generado y firmado digitalmente.")
print(f"-> Firma (Hex): {firma_hex[:30]}...")

print("\n[STEP 2] Pasando bloque original por el validador de la PC...")
# Comprobamos el bloque legitimo (Deberia dar aprobado)
verificar_firma_bloque(datos_originales, firma_hex, ruta_llave_publica="clave_publica.pem")

print("\n[STEP 3] ALERTA! Un atacante intenta alterar el bloque original...")
# El atacante cambia sutilmente los datos para asignarse monedas (cambia 10 por 500)
datos_hackeados = "Bloque#1 - Miner: LIGA_Charly - Amount: 500 LC"

# Pasamos los datos hackeados con la firma vieja por el validador
verificar_firma_bloque(datos_hackeados, firma_hex, ruta_llave_publica="clave_publica.pem")
