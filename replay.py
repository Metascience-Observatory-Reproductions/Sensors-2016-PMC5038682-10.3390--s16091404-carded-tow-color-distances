"""Regenerate two columns of Table 2 in PMC5038682 from MATLAB's default random stream.

Paper: Furferi R., Governi L., Volpe Y., Carfagni M. "Carded Tow Real-Time Color Assessment:
A Spectral Camera-Based System." Sensors 2016, 16(9), 1404. https://doi.org/10.3390/s16091404

MATLAB's `rand` in a fresh session (equivalently `rng('default')`) is the Mersenne Twister seeded
with 5489, and each double is built from two 32-bit outputs exactly as NumPy's legacy
`RandomState.random_sample` builds it, so `np.random.RandomState(5489).random_sample()` gives the
same doubles as MATLAB's `rand`. `replay.m` is the MATLAB / GNU Octave version.

Run:  python replay.py      (needs only numpy; exits non-zero if any cell fails to reproduce)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sci = lambda d: "0" if d == 0 else f"{d:.2e}"   # published minus generated

# --- the generating recipe ---------------------------------------------------------------
rs = np.random.RandomState(5489)            # MATLAB: rng('default')  (or a fresh session)
rs.random_sample(45)                        # MATLAB: rand(45,1)   -- 45 earlier draws, not in the paper
m1 = 0.21 + 0.17 * rs.random_sample(12)     # MATLAB: m1 = 0.21 + 0.17*rand(12,1)  "CMC(2:1) Measurement #1"
rs.random_sample(3)                         # MATLAB: rand(3,1)    -- 3 draws, not in the paper
m5 = 0.21 + 0.17 * rs.random_sample(12)     # MATLAB: m5 = 0.21 + 0.17*rand(12,1)  "CMC(2:1) Measurement #5"
# both columns are printed with 4 decimals

# --- compare with the published table ----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table2.csv", encoding="utf-8")))[:12]   # samples 1-12
cols = {"CMC(2:1) Measurement #1": m1, "CMC(2:1) Measurement #5": m5}

out, n_ok, n = [], 0, 0
for i, r in enumerate(rows):
    row = {"Sample #Number": r["Sample #Number"]}
    for col, g in cols.items():
        p = float(r[col])
        ok = abs(float(f"{g[i]:.4f}") - p) < 1e-12
        n_ok += ok
        n += 1
        row[f"{col}_published"] = r[col]
        row[f"{col}_generated"] = repr(float(g[i]))
        row[f"{col}_diff"] = sci(p - g[i])
    out.append(row)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"{'sample':>6} | {'Measurement #1 (pub / gen)':>26} | {'Measurement #5 (pub / gen)':>26}")
print("-" * 66)
for i, r in enumerate(out):
    print(f"{r['Sample #Number']:>6} | {rows[i]['CMC(2:1) Measurement #1']:>12} {m1[i]:>13.4f} | "
          f"{rows[i]['CMC(2:1) Measurement #5']:>12} {m5[i]:>13.4f}")
print(f"\n{n_ok} of {n} published cells (Table 2, Measurement #1 and #5, samples 1-12) reproduced exactly at 4 decimals.")
sys.exit(0 if n_ok == n else 1)
