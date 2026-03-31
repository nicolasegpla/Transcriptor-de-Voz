import http.server
import socketserver
import os

PORT = 8123
Handler = http.server.SimpleHTTPRequestHandler

os.chdir(os.path.dirname(os.path.abspath(__file__)))

print(f"==================================================")
print(f"🎙️  Servidor iniciado en http://localhost:{PORT}")
print(f"==================================================")
print("IMPORTANTE: Para usar la API gratuita de reconocimiento de voz de Google,")
print(f"DEBES acceder a través de http://localhost:{PORT} en tu navegador.")
print("")
print("Si accedes a través de la IP de tu red local (ej. 192.168.x.x), el navegador")
print("bloqueará el micrófono silenciosamente por políticas de seguridad (requiere HTTPS).")
print("==================================================")

class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

with ReusableTCPServer(("", PORT), Handler) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
