"""CLI do ARA 172 — Vendas sem Pressão."""
import json
import sys

from . import __version__, core
from .server import PORTA, servir

AJUDA = f"""ARA 172 — Vendas sem Pressão
Escuta, valor e objeções com ética, sem sair da sua máquina.

Uso:
  ara172 demo                     demonstração determinística offline
  ara172 analisar <arquivo.json>  avalia respostas e funil do arquivo (JSON)
  ara172 grafico [arquivo]        gráfico SVG da demo (padrão: assets/grafico.svg)
  ara172 serve [porta]            interface web em http://127.0.0.1:{PORTA}
  ara172 --version                mostra a versão
  ara172 --help                   esta ajuda
"""


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "--help"
    try:
        if cmd == "demo":
            sys.stdout.write(core.relatorio_demo())
        elif cmd == "analisar":
            if len(args) != 2:
                raise ValueError("informe o arquivo JSON (ex.: exemplo/vendas-exemplo.json)")
            with open(args[1], encoding="utf-8") as f:
                entrada = json.load(f)
            print(json.dumps(core.analisar(entrada), ensure_ascii=False, indent=2))
        elif cmd == "grafico":
            destino = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(destino, "w", encoding="utf-8") as f:
                f.write(core.grafico_svg())
            print(f"gráfico gravado em {destino}")
        elif cmd in ("serve", "servir"):
            porta = int(args[1]) if len(args) > 1 else PORTA
            if not 1 <= porta <= 65535:
                raise ValueError(f"porta inválida: {porta}")
            servir(porta)
        elif cmd in ("--version", "-v", "versao"):
            print(f"ARA 172 Vendas sem Pressão {__version__}")
        elif cmd in ("--help", "-h", "ajuda"):
            sys.stdout.write(AJUDA)
        else:
            print(f"comando desconhecido: {cmd}\n\n{AJUDA}", file=sys.stderr)
            return 2
    except (ValueError, OSError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0
