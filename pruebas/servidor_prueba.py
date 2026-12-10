"""Servidor local de prueba: sirve la copia del sitio y simula las respuestas de Supabase.

Uso: python servidor_prueba.py <carpeta del sitio> <puerto>
- /rest/v1/perfiles devuelve una cuenta de coordinación ficticia; el resto de tablas, vacías
  (equivale a la plataforma recién publicada, sin contenido editado en la base).
- Las escrituras responden 201 sin guardar nada. No hay conexión con el Supabase real.
"""
import json, os, sys
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

SITIO, PUERTO = sys.argv[1], int(sys.argv[2])
UID = '00000000-0000-4000-8000-000000000001'
PERFIL = {'id': UID, 'nombre': 'Coordinación (prueba)', 'correo': 'coordinacion@prueba.test', 'entidad': 'Prueba local',
          'rol': 'admin', 'creado': '2026-12-09T00:00:00Z', 'acepto_datos': '2026-12-09T00:00:00Z'}


class Manejador(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=SITIO, **k)

    def log_message(self, fmt, *args):
        if '/rest/' in self.path or '/auth/' in self.path or ' 404 ' in (fmt % args):
            sys.stderr.write('%s\n' % (fmt % args))

    def _json(self, datos, codigo=200):
        cuerpo = json.dumps(datos).encode()
        self.send_response(codigo)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Range', f'0-{max(len(datos) - 1, 0)}/{len(datos)}' if isinstance(datos, list) else '*/*')
        self.send_header('Content-Length', str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path.startswith('/rest/v1/'):
            tabla = u.path.split('/')[3]
            return self._json([PERFIL] if tabla == 'perfiles' else [])
        if u.path.startswith('/auth/v1/user'):
            return self._json({'id': UID, 'email': PERFIL['correo'], 'aud': 'authenticated', 'role': 'authenticated'})
        if u.path.startswith('/auth/') or u.path.startswith('/storage/'):
            return self._json({})
        return super().do_GET()

    def do_HEAD(self):
        if urlparse(self.path).path.startswith(('/rest/', '/auth/')):
            return self._json([])
        return super().do_HEAD()

    def do_POST(self):
        n = int(self.headers.get('Content-Length') or 0)
        self.rfile.read(n)
        u = urlparse(self.path)
        if u.path.startswith('/rest/v1/rpc/'):
            return self._json({'error': 'no disponible en la prueba local'}, 400)
        return self._json([], 201)

    do_PATCH = do_POST
    do_DELETE = do_POST


ThreadingHTTPServer(('127.0.0.1', PUERTO), Manejador).serve_forever()
