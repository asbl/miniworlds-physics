"""Serve the physics Pyodide example locally on http://localhost:8000.

Copies the newest built wheels next to this file (build them first with
`python setup.py bdist_wheel` in <repo>/source and in libraries/physics/source),
then serves physics_example.html with CORS enabled.
"""
from http.server import HTTPServer, SimpleHTTPRequestHandler
import glob
import shutil


class CORSRequestHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        super().end_headers()


def copy_newest_wheel(pattern, destination):
    wheels = sorted(glob.glob(pattern))
    if not wheels:
        print(f"No wheel found for {pattern}")
        return
    shutil.copy(wheels[-1], destination)
    print(f"Copied {wheels[-1]} to {destination}")


# miniworlds engine wheel from the main repository, physics wheel from this
# library's own source directory.
copy_newest_wheel("../../../source/dist/miniworlds-4*.whl", "./miniworlds-4-py3-none-any.whl")
copy_newest_wheel(
    "../../source/dist/miniworlds_physics-4*.whl",
    "./miniworlds_physics-4-py3-none-any.whl",
)
# pymunk comes straight from PyPI (PEP 783 wasm wheel) and is installed by
# physics_example.html via micropip — no local wheel needed.

httpd = HTTPServer(("localhost", 8000), CORSRequestHandler)
print("Serving on port 8000 with CORS enabled...")
print("Open http://localhost:8000/physics_example.html")
httpd.serve_forever()
