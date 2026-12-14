# Pipe Weight & Hydro Test Calculator

[![tests](https://github.com/manuarhosen/pipe-weight-hydro-calculator/actions/workflows/tests.yml/badge.svg)](https://github.com/manuarhosen/pipe-weight-hydro-calculator/actions/workflows/tests.yml) ![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

A small, free tool for everyday pipe and tube documentation work:

- **Weight per metre** and **total weight** for any OD × wall, length and quantity
- **Hydrostatic test pressure** by Barlow's formula, in MPa, bar and psi
- Works **offline in the browser** (`index.html`) or from the **command line** (`pipecalc.py`)

![Calculator screenshot](screenshot.png)

**Live page:** https://manuarhosen.github.io/pipe-weight-hydro-calculator/

## How it works

| Result | Formula |
|---|---|
| Weight per metre (kg/m) | π × (OD − t) × t × density ÷ 1000 |
| Test pressure (MPa) | P = 2 × S × t ÷ D (Barlow) |

Densities are typical engineering values (austenitic stainless 7.93, duplex 7.80, carbon steel 7.85 g/cm³).
The allowed stress **S** for the hydro test must come from **your product standard or specification** - the tool does not include any values from a standard.

## Command line

```bash
python pipecalc.py weight --od 60.3 --wall 3.91 --length 6 --qty 50
#   weight per metre : 5.493 kg/m
#   50 x 6.0 m       : 1,647.87 kg

python pipecalc.py hydro --od 60.3 --wall 3.91 --stress 100
#   test pressure    : 12.97 MPa = 129.7 bar = 1,881 psi
```

Run the tests with `python test_pipecalc.py` (or `python -m pytest`).

## Note

This is a helper, not a replacement for your standard: always apply the test pressure, rounding rules and maximum limits stated in the product standard you work to.

---
Made by **Manuar Hosen Khan** - QA/QC & QHSE Documentation · [manuarhosen.com](https://manuarhosen.com) · [LinkedIn](https://www.linkedin.com/in/manuarhosen)
