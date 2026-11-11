"""Runtime of trimesh.remesh.subdivide_loop.

Workload: one default iteration on models/cycloidal.ply (43,368 faces,
multiple bodies), the mesh tests/test_remesh.py subdivides. Prints one
float: milliseconds for the timed call after a single warmup.
"""

import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import trimesh
from trimesh.remesh import subdivide_loop


def main() -> None:
    mesh = trimesh.load(ROOT / "models" / "cycloidal.ply", force="mesh")
    vertices = mesh.vertices
    faces = mesh.faces
    if len(faces) < 40_000:
        raise SystemExit(f"unexpected face count {len(faces)}")

    subdivide_loop(vertices, faces)

    start = time.perf_counter()
    new_vertices, new_faces = subdivide_loop(vertices, faces)
    elapsed_ms = (time.perf_counter() - start) * 1000.0

    if len(new_faces) <= len(faces) or len(new_vertices) <= len(vertices):
        raise SystemExit("subdivision did not refine the mesh")
    print(f"{elapsed_ms:.6f}")


if __name__ == "__main__":
    main()
