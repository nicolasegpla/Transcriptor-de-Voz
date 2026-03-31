# 🎙️ Transcriptor de Voz en Vivo

Un proyecto web ultra liviano que convierte tu voz a texto en tiempo real usando la **Web Speech API** nativa de Google (sin costo y sin necesidad de servicios externos como Whisper).

El proyecto consta únicamente de un archivo HTML (`index.html`) y un servidor básico de Python (`run.py`) para servirlo de manera correcta y sortear las restricciones de seguridad del navegador.

## ✨ Características

- **100% Gratuito:** Utiliza el motor de reconocimiento de voz del navegador (Google). No requiere de API keys ni pagos por transcripción.
- **En vivo:** Muestra la transcripción parcial mientras estás hablando, y luego la confirma en el texto definitivo.
- **Multilenguaje:** Soporta español, inglés, francés, alemán, italiano, portugués, catalán y gallego.
- **Control de confianza:** Una barra visual te indica el grado de confianza (accuracy) de la transcripción en cada frase.
- **Herramientas:** Copia al portapapeles o descarga la transcripción como un archivo `.txt`.
- **Atajos:** Usa la barra espaciadora (`Space`) para iniciar o detener la grabación rápidamente.

## 🚀 Cómo usarlo

Este proyecto no requiere instalar librerías complejas. Solo necesitas tener **Python 3** instalado en tu computadora.

1. Abre tu terminal en la carpeta de este proyecto.
2. Inicia el servidor local de Python:
   ```bash
   python run.py
   ```
3. Abre **Google Chrome** (o Microsoft Edge) e ingresa **ESTRICTAMENTE** a la siguiente dirección:
   👉 **http://localhost:8123**

## ⚠️ IMPORTANTE: Restricciones del navegador

Para que el micrófono funcione y te escuche, es obligatorio cumplir con las políticas de seguridad web de Google:

1. **El navegador importa:** La `Web Speech API` funciona de maravilla en navegadores basados en Chromium (Google Chrome, Microsoft Edge). **Firefox y Brave no son compatibles** o tienen el motor capado.
2. **Localhost es obligatorio:** Debes acceder escribiendo `http://localhost:8123`. Si accedes a través de la IP de tu red local (por ejemplo `http://192.168.0.100:8123`), el navegador detectará que es una red insegura (no-HTTPS) y **bloqueará tu micrófono en silencio**. No te saldrá el pedido de permisos y simplemente no funcionará.

## 🛠️ Tecnologías

- **Frontend:** HTML5, CSS3, JavaScript (Vanilla).
- **Backend:** Python (Módulo estándar `http.server` y `socketserver`).
- **Core API:** `window.webkitSpeechRecognition` (Web Speech API).
