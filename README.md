# 🌐 Liga Network - Protocolo de Minería Democrática

Bienvenido a la **Liga Network**, un protocolo descentralizado de emisión criptográfica diseñado específicamente para proteger la economía de los pequeños nodos y democratizar el acceso a la tecnología.

## 📜 Principios Fundamentales
* **Ley Carlos Ugarte:** Distribución justa de recompensas fijada en el código. El **90%** va directo al nodo minero que aporta su poder de cómputo, y el **10%** se destina al Fondo Global de Desarrollo del Creador para mantener la infraestructura y el crecimiento de la red.
* **Inclusión por Hardware:** El protocolo detecta activamente las capacidades del dispositivo. No necesitas una supercomputadora; puedes aportar valor y minar de manera segura desde un celular, una laptop limitada o una PC de escritorio.
* **Mitigación de Impacto:** Algoritmo optimizado basado en hashes SHA-256 con pausas de enfriamiento integradas, cuidando la vida útil del procesador y la batería en entornos móviles.

## 🚀 Arquitectura del Proyecto
El sistema cuenta con dos componentes principales:
1. **`main.py`**: El núcleo que gestiona el motor matemático de minado y activa la antena de comunicación P2P (`sockets` y `threading`) para escuchar a la red global.
2. **`modules/hardware_detector.py`**: El detector inteligente encargado de auditar los recursos locales y asignar la categoría correspondiente al nodo.

## 🛠️ Cómo Ejecutar un Nodo (Guía Rápida)

Si estás usando **Termux** en Android o una terminal **Linux**, puedes iniciar tu nodo clonando este repositorio y corriendo el script principal:

```bash
cd ~/liga_network
python main.py

