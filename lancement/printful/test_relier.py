#!/usr/bin/env python3
"""Essaie relier.py contre un faux Printful local : aucun accès au vrai compte."""
import json, os, re, subprocess, sys, threading, glob
from http.server import BaseHTTPRequestHandler, HTTPServer
from correspondance import ARTICLES
ICI = os.path.dirname(os.path.abspath(__file__)); recu = []
def neuf(): return {i: {"id": i, "sku": s, "synced": False, "variant_id": None, "sync_product_id": 1} for i, s in enumerate(list(ARTICLES) + ["PT-COF-AFFMUG-M1", "PT-DUO-MP-M1"], 100)}
V = neuf()
class F(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def dit(self, o, c=200): b = json.dumps(o).encode(); self.send_response(c); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path == "/stores": return self.dit({"result": [{"id": 7, "name": "Test", "type": "shopify"}, {"id": 8, "name": "x", "type": "native"}]})
        if self.headers["X-PF-Store-Id"] != "7": return self.dit({"result": "mauvaise boutique"}, 400)
        if self.path.startswith("/sync/products?"): return self.dit({"result": [{"id": 1}] if "offset=0" in self.path else [], "paging": {"total": 1}})
        if self.path == "/sync/products/1": return self.dit({"result": {"sync_variants": list(V.values())}})
        self.dit({"result": {"sync_variant": V[int(self.path.split("/")[-1])]}})
    def do_PUT(self):
        c = json.loads(self.rfile.read(int(self.headers["Content-Length"]))); v = V[int(self.path.split("/")[-1])]; recu.append((v["sku"], c))
        v.update(synced=True, variant_id=c["variant_id"]); self.dit({"result": v})
srv = HTTPServer(("127.0.0.1", 0), F); threading.Thread(target=srv.serve_forever, daemon=True).start()
def lance(*a):
    r = subprocess.run([sys.executable, "-c", "import time,sys,runpy;time.sleep=lambda s:None;sys.argv=['relier.py']+sys.argv[1:];runpy.run_path('relier.py',run_name='__main__')", *a], cwd=ICI, capture_output=True, text=True, env={**os.environ, "PRINTFUL_API": f"http://127.0.0.1:{srv.server_port}", "NO_PROXY": "127.0.0.1"})
    return r.returncode, r.stdout + r.stderr
def verif(nom, ok, info=""): print("OK   " if ok else "ÉCHEC", nom, "" if ok else info); resultats.append(ok)
resultats = []; avant = set(glob.glob(ICI + "/avant-*.json"))
c, t = lance("etat"); verif("état lu sans écrire", c == 0 and not recu and f"0/{len(ARTICLES)}" in t, t)
c, t = lance("relier"); verif("sans --executer, rien n'est envoyé", c == 0 and not recu, t)
c, t = lance("relier", "--sku", "PT-COF-AFFMUG-M1", "--executer"); verif("coffret refusé", c != 0 and not recu, t)
c, t = lance("relier", "--sku", "PT-TOTE-M1", "--executer"); verif("une seule variante, broderie correcte", c == 0 and len(recu) == 1 and recu[0][1]["files"][0]["type"] == "embroidery_apparel_front" and recu[0][1]["options"][0]["value"] == ["#CC3366", "#333366"], t)
c, t = lance("relier", "--executer"); verif("tout relier, sans refaire la première", c == 0 and len(recu) == len(ARTICLES) == len({s for s, _ in recu}), t)
verif("bon article pour chaque SKU", all(x["variant_id"] == ARTICLES[s]["variante"] for s, x in recu)); verif("coffrets et duos intacts", not any(v["synced"] for v in V.values() if v["sku"].startswith(("PT-COF", "PT-DUO"))))
verif("aucun prix envoyé", not any("retail_price" in x for _, x in recu)); verif("un fichier provisoire par SKU", all(os.path.exists(f"{ICI}/fichiers/{s}.png") for s in ARTICLES))
v = next(iter(V.values())); v["variant_id"] = 1; c, t = lance("relier", "--executer"); verif("arrêt si déjà relié à autre chose", c != 0 and len(recu) == len(ARTICLES), t)
for f in set(glob.glob(ICI + "/avant-*.json")) - avant: os.remove(f)
print(f"{sum(resultats)}/{len(resultats)}"); sys.exit(not all(resultats))
