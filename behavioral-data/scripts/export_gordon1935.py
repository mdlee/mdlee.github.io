"""Export Gordon (1935) lifted-weight rankings in Lee–Steyvers–Miller format.

Reads a digitization of Table 2 weight columns (native: subject id + position
assigned to weights A–J) from local/sources/gordon1935/, inverts to LSM layout
(rows = people, columns = list positions, entries = true-order index), and
writes datasets/wisdom-of-crowds/gordon-1935-lifted-weights/.
"""

from __future__ import annotations

import csv
from pathlib import Path

from io_util import load_local_paths, write_data_mat

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "datasets/wisdom-of-crowds/gordon-1935-lifted-weights"


def gordon_to_lsm(gordon_row: list[int]) -> list[int]:
    """Invert item→position ranks to position→item (true-order index)."""
    lsm = [0] * 10
    for true_idx, position in enumerate(gordon_row, start=1):
        lsm[position - 1] = true_idx
    return lsm


def main() -> None:
    paths = load_local_paths()
    src = Path(paths.SOURCES) / "gordon1935" / "table2WeightsNative.csv"
    if not src.is_file():
        raise SystemExit(f"Missing digitized Table 2 weights: {src}")

    rows: dict[int, list[int]] = {}
    with src.open() as f:
        for line in csv.reader(f):
            if not line:
                continue
            sid = int(line[0])
            ranks = [int(x) for x in line[1:11]]
            if sorted(ranks) != list(range(1, 11)):
                raise SystemExit(f"Subject {sid} is not a permutation: {ranks}")
            rows[sid] = ranks
    missing = [i for i in range(1, 201) if i not in rows]
    if missing:
        raise SystemExit(f"Missing subjects: {missing}")

    OUT.mkdir(parents=True, exist_ok=True)
    # Paper: 16 g to 17.6 g by equal steps (10 weights ⇒ step 1.6/9 g)
    labels = [
        f"{16.0 + i * (17.6 - 16.0) / 9:.2f} g (weight {chr(65 + i)})"
        for i in range(10)
    ]
    with (OUT / "tasks.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["liftedWeights"])
        for lab in labels:
            w.writerow([lab])

    with (OUT / "liftedWeights.csv").open("w", newline="") as f:
        w = csv.writer(f)
        for sid in range(1, 201):
            w.writerow(gordon_to_lsm(rows[sid]))

    write_data_mat(OUT)
    print(f"OK gordon-1935-lifted-weights: n=200 ranks=10 -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
