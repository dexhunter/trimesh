"""Peak traced bytes for trimesh.exchange.stl.export_stl_ascii.

Workload: binary models/counter.unitsmm.STL (83,750 faces) loaded with
process=False, which is how an STL is exported without welding vertices.
Prints one integer: tracemalloc peak during the export call.
"""

import gc
import sys
import tracemalloc
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import trimesh
from trimesh.exchange.stl import export_stl_ascii


def main() -> None:
    mesh = trimesh.load(
        ROOT / "models" / "counter.unitsmm.STL", process=False, force="mesh"
    )
    # Face normals are cached. Warm them so the peak is the exporter
    # (format string, star-unpacked coordinates, scratch blob), not the
    # first normal solve.
    mesh.face_normals
    gc.collect()

    tracemalloc.start(1)
    tracemalloc.reset_peak()
    text = export_stl_ascii(mesh)
    _current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    if not isinstance(text, str) or len(text) < 20_000_000 or not text.startswith("solid"):
        raise SystemExit(f"unexpected ASCII STL ({type(text).__name__}, len={len(text)})")
    print(peak)


if __name__ == "__main__":
    main()
