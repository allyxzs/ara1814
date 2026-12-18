"""CLI: demo | convert <file.json> | grafico <file.svg> | serve | --version"""
import json
import sys
from pathlib import Path
from .core import convert, demo_result, grafico_svg

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    cmd = argv[0] if argv else "demo"
    if cmd in ("--version", "version"):
        print("ara1814 1.0.0")
    elif cmd == "demo":
        print(json.dumps(demo_result(), indent=2))
    elif cmd == "convert":
        if len(argv) < 2:
            print("usage: ara1814 convert <file.json>", file=sys.stderr)
            return 2
        print(json.dumps(convert(json.loads(Path(argv[1]).read_text(encoding="utf-8"))), indent=2))
    elif cmd == "grafico":
        if len(argv) < 2:
            print("usage: ara1814 grafico <file.svg>", file=sys.stderr)
            return 2
        Path(argv[1]).write_text(grafico_svg(), encoding="utf-8")
    elif cmd == "serve":
        from .server import serve
        print("ARA 1814 Currency Trip Calculator at http://127.0.0.1:18140")
        serve()
    else:
        print("commands: demo | convert <file.json> | grafico <file.svg> | serve | --version", file=sys.stderr)
        return 2
    return 0
