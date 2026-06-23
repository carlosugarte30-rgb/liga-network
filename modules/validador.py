import hashlib
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives import serialization

def verificar_firma_bloque(datos_bloque, firma_hex, ruta_llave_publica="clave_publica.pem"):
    """
    Usa la matematica de RSA para comprobar si el bloque fue firmado
    por el verdadero dueno de la llave privada.
    """
    try:
        # 1. Cargamos la llave publica del creador
        with open(ruta_llave_publica, "rb") as f:
            llave_publica = serialization.load_pem_public_key(f.read())

        # 2. Convertimos la firma de texto hexadecimal a bytes reales
        firma_bytes = bytes.fromhex(firma_hex)

        # 3. La libreria cryptography hace la magia matematica de verificacion
        llave_publica.verify(
            firma_bytes,
            datos_bloque.encode('utf-8'),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        print("OK - [VALIDADOR] Firma digital VALIDA! El bloque es legitimo.")
        return True
    except Exception:
        print("ALERT - [SEGURIDAD] Firma INVALIDA! Intento de fraude detectado.")
        return False

if __name__ == "__main__":
    print("[SISTEMA] Modulo validador cargado correctamente.")
