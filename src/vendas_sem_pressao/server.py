"""Servidor HTTP local (127.0.0.1:1720), só stdlib."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import core
from .web import PAGINA

PORTA = 1720
LIMITE = 1024 * 1024


class Manipulador(BaseHTTPRequestHandler):
    def log_message(self, *args):  # sem log de acesso
        pass

    def _json(self, status, dados):
        corpo = json.dumps(dados, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        rota = self.path.split("?")[0]
        if rota == "/":
            corpo = PAGINA.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Security-Policy",
                             "default-src 'self'; style-src 'unsafe-inline'; "
                             "script-src 'unsafe-inline'; img-src 'self' data:; "
                             "connect-src 'self'; base-uri 'none'")
            self.end_headers()
            self.wfile.write(corpo)
        elif rota == "/api/health":
            self._json(200, {"ok": True, "agente": "ara172", "porta": PORTA})
        elif rota == "/api/demo":
            self._json(200, core.demo())
        elif rota == "/api/analisar":
            self._json(405, {"erro": "use POST nesta rota"})
        else:
            self._json(404, {"erro": "rota não encontrada"})

    def do_POST(self):
        rota = self.path.split("?")[0]
        if rota != "/api/analisar":
            self._json(404, {"erro": "rota não encontrada"})
            return
        tamanho = int(self.headers.get("Content-Length") or 0)
        if tamanho > LIMITE:
            self._json(400, {"erro": "corpo maior que 1 MiB"})
            return
        try:
            entrada = json.loads(self.rfile.read(tamanho).decode("utf-8"))
            self._json(200, core.analisar(entrada))
        except (ValueError, UnicodeDecodeError) as e:
            self._json(400, {"erro": str(e)})


def criar_servidor(porta=PORTA):
    return ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)


def servir(porta=PORTA):
    servidor = criar_servidor(porta)
    print(f"ARA 172 — Vendas sem Pressão em http://127.0.0.1:{porta} (só nesta máquina)")
    servidor.serve_forever()
