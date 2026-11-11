"""Peak traced bytes for trimesh.exchange.stl.load_stl_ascii.

Workload: ASCII STL produced from models/counter.unitsmm.STL (83,750
faces, about 24 MB of text). The export is setup and is not measured.
Prints one integer: tracemalloc peak during the load call.
"""

import gc
import io
import sys
import tracemalloc
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import trimesh
from trimesh.exchange.stl import export_stl_ascii, load_stl_ascii


def main() -> None:
    mesh = trimesh.load(
        ROOT / "models" / "counter.unitsmm.STL", process=False, force="mesh"
    )
    mesh.face_normals
    raw = export_stl_ascii(mesh).encode("utf-8")
    del mesh
    gc.collect()

    stream = io.BytesIO(raw)
    tracemalloc.start(1)
    tracemalloc.reset_peak()
    loaded = load_stl_ascii(stream)
    _current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    vertices = loaded["vertices"]
    if len(vertices) != 251_250:
        raise SystemExit(f"unexpected vertex count {len(vertices)}")
    print(peak)


if __name__ == "__main__":
    main()
