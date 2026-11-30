"""Serve the physics Pyodide example locally on http://localhost:8000.

Copies the newest built wheels next to this file (build them first with
`python setup.py bdist_wheel` in <repo>/source and in libraries/physics/source),
then serves physics_example.html with CORS enabled.
"""
import shutil
from functools import partial
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path


EXAMPLE_DIR = Path(__file__).resolve().parent
PHYSICS_ROOT = EXAMPLE_DIR.parents[1]
ENGINE_ROOT = PHYSICS_ROOT.parents[1]


class CORSRequestHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        super().end_headers()


def copy_newest_wheel(dist, pattern, filename):
    wheels = sorted(dist.glob(pattern))
    if not wheels:
        print(f"No wheel found in {dist} for {pattern}")
        return
    destination = EXAMPLE_DIR / filename
    shutil.copy(wheels[-1], destination)
    print(f"Copied {wheels[-1]} to {destination}")


# miniworlds engine wheel from the main repository, physics wheel from this
# library's own source directory.
copy_newest_wheel(
    ENGINE_ROOT / "source" / "dist", "miniworlds-4*.whl", "miniworlds-4-py3-none-any.whl"
)
copy_newest_wheel(
    PHYSICS_ROOT / "source" / "dist",
    "miniworlds_physics-4*.whl",
    "miniworlds_physics-4-py3-none-any.whl",
)
# pymunk comes straight from PyPI (PEP 783 wasm wheel) and is installed by
# physics_example.html via micropip — no local wheel needed.

httpd = HTTPServer(("localhost", 8000), partial(CORSRequestHandler, directory=EXAMPLE_DIR))
print("Serving on port 8000 with CORS enabled...")
print("Open http://localhost:8000/physics_example.html")
httpd.serve_forever()
