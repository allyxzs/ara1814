import json
import sys
import threading
import unittest
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from currency_trip.core import convert, demo_result, grafico_svg
from currency_trip.web import DICIONARIOS, PAGINA

class CoreTests(unittest.TestCase):
    def test_demo_numbers(self):
        r = demo_result()
        self.assertEqual(r["gross"], 10800.0)
        self.assertEqual(r["cashNet"], 4131.0)
        self.assertEqual(r["cardNet"], 6408.72)
        self.assertEqual(r["net"], 10539.72)
        self.assertEqual(r["effectiveRate"], 5.2699)
        self.assertEqual(r["verdict"], "card")
    def test_scenarios_and_per_day(self):
        r = demo_result()
        self.assertEqual(r["scenarios"]["cashOnly"], 10449.0)
        self.assertEqual(r["scenarios"]["cardOnly"], 10681.2)
        self.assertEqual(r["perDay"], 1053.97)
    def test_validation(self):
        with self.assertRaises(ValueError):
            convert({"amount": 0, "rate": 5, "days": 3})
        with self.assertRaises(ValueError):
            convert({"amount": 100, "rate": 5, "cashPct": 140, "days": 3})
    def test_chart_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("effective rate", grafico_svg())

class I18nTests(unittest.TestCase):
    def test_same_keys(self):
        keys = sorted(DICIONARIOS["en"])
        self.assertEqual(sorted(DICIONARIOS["pt"]), keys)
        self.assertEqual(sorted(DICIONARIOS["es"]), keys)
        for lang in ("en", "pt", "es"):
            for k in keys:
                self.assertTrue(DICIONARIOS[lang][k])
    def test_selector_and_default(self):
        self.assertIn('data-lang="en"', PAGINA)
        self.assertIn('data-lang="pt"', PAGINA)
        self.assertIn('data-lang="es"', PAGINA)
        self.assertIn("localStorage.getItem('ara1814-lang')||'en'", PAGINA)
    def test_readmes_link_each_other(self):
        root = Path(__file__).resolve().parent.parent
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            txt = (root / name).read_text(encoding="utf-8")
            self.assertIn("README.pt-BR.md", txt)
            self.assertIn("README.es.md", txt)
            self.assertIn("assets/demo.gif", txt)

class ServerTests(unittest.TestCase):
    def test_health_and_demo(self):
        from http.server import ThreadingHTTPServer
        from currency_trip.server import Handler
        srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        port = srv.server_address[1]
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as resp:
                self.assertEqual(json.load(resp), {"ok": True, "agente": "ara1814", "porta": 18140})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as resp:
                self.assertIn("verdict", json.load(resp))
        finally:
            srv.shutdown()

if __name__ == "__main__":
    unittest.main()
