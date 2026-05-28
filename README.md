# Sistema de Gestión de Notas

Este proyecto es un módulo profesional desarrollado en Python para automatizar, calcular y clasificar calificaciones académicas, garantizando un flujo de trabajo estandarizado y el cumplimiento de las buenas prácticas de desarrollo.

## ⚙️ Variables de Entorno (.env)

El sistema requiere un archivo `.env` en la raíz con la siguiente configuración:

- `APP_NAME`: El nombre de la aplicación o sistema.
- `VERSION`: Versión actual del desarrollo (ej. 1.0.0).
- `MAX_NOTA`: La calificación máxima posible en la escala local.
- `MIN_APROBACION`: La nota mínima requerida para aprobar.

## 🛠️ Instalación y Configuración

Siga estos pasos para configurar el entorno de desarrollo local:

1. **Clonar el repositorio:**
   ```bash
   git clone <URL_DE_GITHUB>
   cd sistema-notas
2. Crear y activar el entorno virtual (.venv):

Bash
python -m venv .venv
# En Windows (CMD):
.venv\Scripts\activate
# En Linux/Mac:
source .venv/bin/activate
3. Instalar las dependencias con versiones fijas:

Bash
pip install -r requirements.txt