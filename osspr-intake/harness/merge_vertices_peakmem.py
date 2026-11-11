"""Peak traced bytes for trimesh.grouping.merge_vertices.

Workload: models/counter.unitsmm.STL loaded with process=False so the
251,250 unindexed corners are still duplicated, then welded. Prints one
integer: tracemalloc peak during merge_vertices.
"""

import gc
import sys
import tracemalloc
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import trimesh
from trimesh.grouping import merge_vertices


def main() -> None:
    mesh = trimesh.load(
        ROOT / "models" / "counter.unitsmm.STL", process=False, force="mesh"
    )
    before = len(mesh.vertices)
    gc.collect()

    tracemalloc.start(1)
    tracemalloc.reset_peak()
    merge_vertices(mesh)
    _current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    after = len(mesh.vertices)
    if after >= before or after < 1000:
        raise SystemExit(f"unexpected merge {before} -> {after}")
    print(peak)


if __name__ == "__main__":
    main()
