# Reproducing data in "Carded Tow Real-Time Color Assessment: A Spectral Camera-Based System" with a random number generator

## Summary

- Two of the four value columns of Table 2, "CMC(2:1) Measurement #1" and "CMC(2:1) Measurement
  #5" for samples 1–12, are reproduced exactly: **24 of 24 cells** at the printed 4 decimals.
- The recipe is `0.21 + 0.17*rand(12,1)` in a fresh MATLAB session (`rng('default')`, the
  Mersenne Twister with seed 5489), taking draws 46–57 and 61–72 of the stream. The same doubles
  come from NumPy's `RandomState(5489)`.
- The paper presents Table 2 as the CMC(2:1) colour distances between the real-time system and a
  laboratory spectrophotometer for 12 tows, used to validate the system. It does not say any
  values were simulated.
- The table's printed means and standard deviations agree with the published values, and the
  text's summary ("an average value equal to 0.3002") is the mean of the table's last column.
  The other two columns, "CMC(2:1) Measurement #10" and "Mean Value for the 10 Readings", are
  not reproduced by any indexed generator.

## Paper

Rocco Furferi, Lapo Governi, Yary Volpe, Monica Carfagni. "Carded Tow Real-Time Color
Assessment: A Spectral Camera-Based System." *Sensors* 2016, 16(9), 1404.
[doi:10.3390/s16091404](https://doi.org/10.3390/s16091404) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC5038682). Published 31 August 2016.

## Table

Table 2 has 12 rows ("Sample #Number" 1–12), a "Mean value" row and a "Standard Deviation" row,
and four value columns: "CMC(2:1) Measurement #1", "CMC(2:1) Measurement #5", "CMC(2:1)
Measurement #10" and "Mean Value for the 10 Readings". Its caption is "Composition and
characteristics of the fabric used for reference.", the same caption as Table 1.
The transcription is `table2.csv`; it agrees with the article PDF.

What the paper says the values are (Section 4, Discussion):

- "In order to properly validate the system, a number of tows have been selected as
  verification samples and a set of additional measurements have been carried out by using
  workbench spectrophotometer equipping the company laboratory."
- "More in detail, for a set of 12 tows, the continuous carding process has been stopped every
  30 s and data are acquired using the proposed system (10 measurements in total for each of the
  12 tows)."
- The tow portions were measured with the spectrophotometer and "compared, in terms of CMC(2:1)
  distance" with the real-time system's averaged reflectance. "The results of this comparison
  are listed in Table 2."
- "Overall results show that the colorimetric distance between the reflectance acquired with
  the real-time system and the corresponding reflectance acquired using the spectrophotometer
  remains lower than 0.35 with an average value equal to 0.3002."

The Author Contributions say that R. Furferi, L. Governi and Y. Volpe "also performed
experimental campaign and analyzed, together with M. Carfagni, the acquired data." The article
has no data availability statement and no supplementary data.

## Finding

The two columns are reproduced by these lines run in a fresh MATLAB session:

```matlab
rng('default')                  % MATLAB's startup state: Mersenne Twister, seed 5489
rand(45,1);                     % 45 earlier draws
m1 = 0.21 + 0.17*rand(12,1);    % "CMC(2:1) Measurement #1", samples 1-12
rand(3,1);                      % 3 draws not in the table
m5 = 0.21 + 0.17*rand(12,1);    % "CMC(2:1) Measurement #5", samples 1-12
% printed with 4 decimals
```

- Both columns are uniform draws between 0.21 and 0.38, printed to 4 decimals. All 24
  published values lie in that range (0.2302–0.3732 and 0.2336–0.3731).
- They come from one stream: Measurement #1 is draws 46–57 and Measurement #5 is draws 61–72,
  with 3 draws between them that do not appear in the table.
- No derived column follows from them. The "Mean Value for the 10 Readings" averages ten
  readings, of which the table prints only three; it is not reproduced (see *Not explained*).
- The paper does not say that any values in Table 2 were simulated. It presents them as
  measurements on 12 tows.

Run `python replay.py` (NumPy only) or `octave --no-gui --quiet replay.m` (MATLAB or GNU Octave)
to regenerate the columns and compare them cell by cell. `replay.py` writes `compare.csv` and
ends with:

    24 of 24 published cells (Table 2, Measurement #1 and #5, samples 1-12) reproduced exactly at 4 decimals.

## Published vs generated values

Table 2, samples 1–12. "Published" is the value as printed, and "generated" is the output of the
recipe above rounded to 4 decimals; `compare.csv` has the unrounded values and the difference.
All 24 pairs are identical.

<table>
  <thead>
    <tr>
      <th rowspan="2">Sample #Number</th>
      <th colspan="2">CMC(2:1) Measurement #1</th>
      <th colspan="2">CMC(2:1) Measurement #5</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th><th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="center">1</td><td align="right">0.2933</td><td align="right">0.2933</td><td align="right">0.3377</td><td align="right">0.3377</td></tr>
    <tr><td align="center">2</td><td align="right">0.2857</td><td align="right">0.2857</td><td align="right">0.2534</td><td align="right">0.2534</td></tr>
    <tr><td align="center">3</td><td align="right">0.3199</td><td align="right">0.3199</td><td align="right">0.2960</td><td align="right">0.2960</td></tr>
    <tr><td align="center">4</td><td align="right">0.3306</td><td align="right">0.3306</td><td align="right">0.3288</td><td align="right">0.3288</td></tr>
    <tr><td align="center">5</td><td align="right">0.3383</td><td align="right">0.3383</td><td align="right">0.3615</td><td align="right">0.3615</td></tr>
    <tr><td align="center">6</td><td align="right">0.2569</td><td align="right">0.2569</td><td align="right">0.3731</td><td align="right">0.3731</td></tr>
    <tr><td align="center">7</td><td align="right">0.3255</td><td align="right">0.3255</td><td align="right">0.3030</td><td align="right">0.3030</td></tr>
    <tr><td align="center">8</td><td align="right">0.3214</td><td align="right">0.3214</td><td align="right">0.2336</td><td align="right">0.2336</td></tr>
    <tr><td align="center">9</td><td align="right">0.2376</td><td align="right">0.2376</td><td align="right">0.2354</td><td align="right">0.2354</td></tr>
    <tr><td align="center">10</td><td align="right">0.2302</td><td align="right">0.2302</td><td align="right">0.2538</td><td align="right">0.2538</td></tr>
    <tr><td align="center">11</td><td align="right">0.2947</td><td align="right">0.2947</td><td align="right">0.3529</td><td align="right">0.3529</td></tr>
    <tr><td align="center">12</td><td align="right">0.3732</td><td align="right">0.3732</td><td align="right">0.2532</td><td align="right">0.2532</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **The summary rows agree with the table.** Recomputed from samples 1–12, the column means
   are 0.30061, 0.29853 and 0.30083 (printed 0.3006, 0.2985, 0.3008), and the sample (n − 1)
   standard deviations are 0.04281, 0.05157 and 0.05344 (printed 0.0428, 0.0516, 0.0534). The
   population (n) SDs, 0.04099, 0.04937 and 0.05116, do not match. The mean of the "Mean Value
   for the 10 Readings" column is 0.30015 (printed 0.3002), the figure the text reports.
2. **The text's "lower than 0.35".** The text says the distance "remains lower than 0.35". In
   the table, 5 of the 36 individual readings exceed 0.35 (1 in Measurement #1, 3 in #5, 1 in
   #10; maximum 0.3732), and so does 1 of the 12 ten-reading means (sample 5, 0.3528).
3. **Repeated means.** In "Mean Value for the 10 Readings", samples 11 and 12 (0.2913, 0.2906)
   repeat samples 1 and 2 exactly. No value repeats within any of the three measurement columns.
4. **Implied unpublished readings.** Each sample's 10-reading mean implies a mean for its 7
   unprinted readings of 0.2652–0.3548. All lie inside 0.21–0.38, so the printed means are
   arithmetically possible; this check cannot tell how they were obtained.
5. **The other two columns against the same stream.** Over the first 20,000 draws of the
   seed-5489 stream, the best linear fit of 12 consecutive draws to Measurement #1 or #5 has
   |r| = 0.9999998 (at draws 46 and 61). For Measurement #10 the best is 0.9403 and for the
   10-reading mean 0.8856 (0.9230 and 0.8708 in reverse order), with largest residuals of 0.019–0.049:
   no fit.

## Not explained

- **"CMC(2:1) Measurement #10".** No indexed generator and seed reproduces it, in order, sorted
  or as a trend (`screen/`: `rngdetect` screen of all four columns, 1,105 seeds × 29 generator
  families; only Measurement #1 and #5 are found). It has the same range as the reproduced
  columns (0.2122–0.3716). It may come from a stream or seed outside the index, from draws that
  were transformed, or from measurement.
- **"Mean Value for the 10 Readings".** Not reproduced either (same screen, and observation 5).
  The table prints only 3 of the 10 readings it averages, so it cannot be recomputed. Its
  repeated values (observation 3) are not explained.
- **The 45 draws before Measurement #1 and the 3 between the two columns.** What they were
  used for is unknown. Scaled the same way, the 3 between-block draws would be 0.2679, 0.3095
  and 0.2480 (`checks.py`, observation 6); none of these appears in the paper.
- **The caption.** Table 2's caption repeats Table 1's ("Composition and characteristics of the
  fabric used for reference."), which describes the reference fabric rather than the
  validation measurements.

## Open checks

- Ask the authors for the raw readings behind Table 2 (all 10 per tow, and the
  spectrophotometer measurements).
- No earlier version (thesis, preprint or conference paper) with this table was found in one
  web search; the University of Florence repository (FLORE) holds the published version.
- The paper says the software "was developed using C++ language". Which environment produced
  the draws is not established; the stream is MATLAB's default and NumPy's `RandomState(5489)`.
- Figures 11–14 report further measurements from the system; they were not checked.

## Technical notes

- **Stream positions.** The reproduced blocks start at 0-based positions 45 and 60, i.e.
  3 × 15 and 4 × 15. That is also what MATLAB's column-major layout gives for rows 1–12 of
  columns 4 and 5 of a 15-row matrix `0.21 + 0.17*rand(15, n)`. The sequential recipe above and
  the matrix layout draw the same doubles; which one was used is not known.
- **MATLAB and NumPy.** MATLAB's `rand` in a fresh session and
  `np.random.RandomState(5489).random_sample()` build each double from two 32-bit Mersenne
  Twister words the same way, so they give identical values. `replay.m` checks the first two
  draws (0.8147, 0.9058) before reproducing the table.
- **Rounding.** Every value is the generated value rounded to 4 decimals; the largest
  difference in `compare.csv` is 4.97e-05, within half the last printed digit.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 2, column 'CMC(2:1) Measurement #1' | `np.random.seed(5489)`, then `0.21 + 0.17 * np.random.random_sample(57)` | `rng('default')`, then `0.21 + 0.17 * rand(57, 1)` | 45–56 | 12 of 12 |
| F1B2 | Table 2, column 'CMC(2:1) Measurement #5' | `np.random.seed(5489)`, then `0.21 + 0.17 * np.random.random_sample(72)` | `rng('default')`, then `0.21 + 0.17 * rand(72, 1)` | 60–71 | 12 of 12 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `table2.csv` | Table 2 as published (all rows, including the summary rows), transcribed from the article XML and checked against the PDF |
| `replay.py` | regenerates the two columns with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave (Octave loads the MT19937 state file) |
| `checks.py` | consistency checks that need no generator, and the stream scan for the two unreproduced columns |
| `compare.csv` | published value, generated value (the generator's exact output) and diff (published − generated), written by `replay.py` |
| `screen/` | the `rngdetect` screen of all four columns (`table2_samples_1-12.csv` and its JSON result) |
| `requirements.txt` | `numpy` |
| `sources/` | the article PDF for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgments). "The present work was partially supported by New Mill S.p.a. company."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
