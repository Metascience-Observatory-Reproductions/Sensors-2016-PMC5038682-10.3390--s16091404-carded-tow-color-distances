"""Consistency checks on Table 2 of PMC5038682 that need no generator, plus the evidence that the
other two columns are not reproduced by MATLAB's default stream.

Run:  python checks.py      (needs only numpy)
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table2.csv", encoding="utf-8")))
data, mean_row, sd_row = rows[:12], rows[12], rows[13]
COLS = ["CMC(2:1) Measurement #1", "CMC(2:1) Measurement #5", "CMC(2:1) Measurement #10",
        "Mean Value for the 10 Readings"]
X = {c: np.array([float(r[c]) for r in data]) for c in COLS}

print("1. Summary rows ('Mean value', 'Standard Deviation') recomputed from samples 1-12")
for c in COLS:
    x = X[c]
    sd_pub = sd_row[c] or "(not printed)"
    print(f"   {c:32s} mean {x.mean():.5f} (printed {mean_row[c]}); "
          f"SD n-1 {x.std(ddof=1):.5f}, SD n {x.std(ddof=0):.5f} (printed {sd_pub})")

print("\n2. The text: distance 'remains lower than 0.35 with an average value equal to 0.3002'")
for c in COLS:
    x = X[c]
    print(f"   {c:32s} {int((x > 0.35).sum()):2d} of 12 above 0.35; min {x.min():.4f}, max {x.max():.4f}")
three = np.r_[X[COLS[0]], X[COLS[1]], X[COLS[2]]]
print(f"   pooled Measurement #1, #5, #10: {int((three > 0.35).sum())} of 36 above 0.35; "
      f"mean of 'Mean Value' column {X[COLS[3]].mean():.4f}")

print("\n3. Repeated values in 'Mean Value for the 10 Readings'")
mv = [r[COLS[3]] for r in data]
for i in range(12):
    for j in range(i + 1, 12):
        if mv[i] == mv[j]:
            print(f"   sample {i + 1} and sample {j + 1}: both {mv[i]}")
for c in COLS[:3]:
    v = [r[c] for r in data]
    print(f"   {c:32s} distinct values: {len(set(v))} of 12")

print("\n4. Mean of the 7 unpublished readings implied by each sample's 10-reading mean")
implied = (10 * X[COLS[3]] - X[COLS[0]] - X[COLS[1]] - X[COLS[2]]) / 7
print("   " + " ".join(f"{v:.4f}" for v in implied))
print(f"   range {implied.min():.4f} to {implied.max():.4f} (all inside 0.21-0.38: "
      f"{bool(((implied > 0.21) & (implied < 0.38)).all())})")

print("\n5. All four columns against MATLAB's default stream (seed 5489); #1 and #5 are the control")
s = np.random.RandomState(5489).random_sample(20000)
W = np.lib.stride_tricks.sliding_window_view(s, 12)
Wc = (W - W.mean(1, keepdims=True)) / W.std(1, keepdims=True)
for c in COLS:
    y = X[c]
    for label, yy in (("in order", y), ("reversed", y[::-1])):
        r = Wc @ ((yy - yy.mean()) / yy.std()) / 12
        k = int(np.argmax(np.abs(r)))
        a_b = np.polyfit(W[k], yy, 1)
        resid = np.abs(np.polyval(a_b, W[k]) - yy).max()
        print(f"   {c:32s} {label:8s}: best |r| over 12 consecutive draws at positions 0-19999 = "
              f"{abs(r[k]):.7f} (start {k}); max residual of best affine fit {resid:.5f}")
g = 0.21 + 0.17 * s

print("\n6. The draws between and around the reproduced blocks (0.21 + 0.17*u, 4 decimals)")
print("   positions 57-59 (between Measurement #1 and #5):",
      " ".join(f"{v:.4f}" for v in g[57:60]))
print("   positions 72-74 (after Measurement #5):", " ".join(f"{v:.4f}" for v in g[72:75]))
