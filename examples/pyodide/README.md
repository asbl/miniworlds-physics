# miniworlds_physics im Browser (Pyodide)

`physics_example.html` führt eine `PhysicsWorld` mit pymunk im Browser aus:
Pyodide v314.0.8 (CPython 3.14), pygame-ce aus dem Pyodide-Lockfile, pymunk
7.4.0 als wasm-Wheel direkt von PyPI (PEP 783, `pyemscripten_2026_0`), dazu
die lokal gebauten Wheels von miniworlds und miniworlds_physics.

Starten:

```sh
cd libraries/physics/examples/pyodide
python serve.py
# dann im Browser: http://localhost:8000/physics_example.html
```

Voraussetzung: Wheels bauen mit `python setup.py bdist_wheel` in `source/`
(Hauptrepo) und `libraries/physics/source/`; `serve.py` kopiert die neuesten
4.x-Wheels automatisch an die erwarteten Namen. Wheel-URLs lassen sich über
Query-Parameter überschreiben: `?miniworlds-wheel=`, `?physics-wheel=`,
`?pymunk-spec=`.

Dasselbe Beispiel liegt auch in `libraries/examples/pyodide/`
(`physics_example.html`).
