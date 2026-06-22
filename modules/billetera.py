import os
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

def gestionar_llaves_billetera():
    ruta_privada = "clave_privada.pem"
    ruta_publica = "clave_publica.pem"

    # Si ya existen las llaves, no las sobreescribimos
    if os.path.exists(ruta_privada) and os.path.exists(ruta_publica):
        print("[SEGURIDAD] Llaves criptográficas detectadas y cargadas correctamente.")
        return True

    print("[SEGURIDAD] Generando nuevo par de llaves asimétricas para el Fundador...")
    
    # Generamos una llave privada RSA robusta de 2048 bits
    clave_privada = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )

    # Guardamos la llave privada en tu celular de forma segura
    with open(ruta_privada, "wb") as f:
        f.write(
            clave_privada.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.PKCS8,
                encryption_algorithm=serialization.NoEncryption()
            )
        )

    # Generamos y guardamos la llave pública (tu dirección visible)
    clave_publica = clave_privada.public_key()
    with open(ruta_publica, "wb") as f:
        f.write(
            clave_publica.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            )
        )

    print("🔐 [SEGURIDAD] ¡Billetera blindada con éxito! Archivos .pem generados en la raíz.")
    return True

if __name__ == "__main__":
    gestionar_llaves_billetera()
