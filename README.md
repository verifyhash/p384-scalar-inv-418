# NIST P-384 (secp384r1) Scalar Inversion (`n - 2`) — 418-Op Addition Chain (`379 S + 39 M`)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25073707.svg)](https://doi.org/10.5281/zenodo.25073707)

Author: **VerifyHash** (<https://verifyhash.com>)  
Date: 2026

A verified, constant-time Fermat addition chain for **NIST P-384 / secp384r1 (TLS 1.3, CNSA 2.0, FIPS 186-4)** scalar inversion ($x^{-1} \equiv x^{n-2} \pmod n$):

```text
n     = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFC7634D81F4372DDF581A0DB248B0A77AECEC196ACCC52973
n - 2 = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFC7634D81F4372DDF581A0DB248B0A77AECEC196ACCC52971
```

## Summary

- **Total operations:** **`418`** (`379` squarings + `39` multiplications)
- **One operation shorter than the previous best listed chain:** the chain previously listed on [`additionchains.com`](https://additionchains.com/LargeChains.html) (Brian Smith, 2026) has length `419 = 377S + 42M`. This chain is `418 = 379S + 39M`: **1 operation shorter** and **3 fewer multiplications**, so it is also cheaper at every `S/M < 1.50` (`0.8S + M`: `342.20` vs `343.60`).
- **Listed:** since 10 December 2026 this chain is the one listed for NIST P-384 scalar inversion at [`additionchains.com`](https://additionchains.com/LargeChains.html).
- **Against `mmcloughlin/addchain` v0.4.0:** **`-16` ops shorter** (`418` vs `434 = 381S + 53M`, `addchain search`, default settings).
- **Peak live registers:** **`17`** 384-bit registers in-place (`816 bytes`; `18` in pure SSA = `864 bytes`).
- Neither chain is proved globally optimal.

## Cost Comparison Across `S/M` Ratios

| S/M Ratio | Profile | Binary (`383S+287M`) | `addchain` (`381S+53M`) | Previous Best (`377S+42M`, Brian Smith 2026) | **This Chain (`379S+39M`)** | Margin vs Previous Best |
|---:|---|---:|---:|---:|---:|---:|
| **0.70** | Fast squaring | 555.10 | 319.70 | 305.90 | **304.30** | **-1.60 M** |
| **0.75** | Lower bound | 574.25 | 338.75 | 324.75 | **323.25** | **-1.50 M** |
| **0.80** | Standard (`0.8S + M`) | 593.40 | 357.80 | 343.60 | **342.20** | **-1.40 M** |
| **0.85** | Modern x86 | 612.55 | 376.85 | 362.45 | **361.15** | **-1.30 M** |
| **0.92** | Heavy Montgomery | 639.36 | 403.52 | 388.84 | **387.68** | **-1.16 M** |
| **1.00** | Unweighted length (`S + M`) | 670 | 434 | 419 | **418** | **-1 op** |

## Files

- `p384_scalar_inv_379s_39m.acc` — Human-readable `addchain`-style schedule (`double`, `shift`, `add`).
- `chain_steps.txt` — Explicit 418-step strictly increasing index representation (`a[k] = a[i] + a[j]`, `a[0] = 1`).
- `p384-scalar-inverse-418.txt` — Strictly increasing one-integer-per-line format (`419` lines, `additionchains.com` format).
- `compare.py` — Side-by-side check against Brian Smith's chain, previously listed on `additionchains.com` (see below).
- `verify.py` — Zero-dependency Python verifier checking all three files from `{1}`, exact `(S, M)` counts, and 100 random 384-bit modular inverses (`inv(x) * x == 1 mod n`).

## Quick Verification

```bash
python3 verify.py
```

## Compare with Brian Smith's chain

```bash
python3 compare.py
```

Downloads Brian Smith's chain (2026), which was listed on [`additionchains.com`](https://additionchains.com/LargeChains.html) before this one and is still served there, and checks it and this repository's chain with the same rules: valid chain from 1, ends at `n - 2`, the same S/M counting, and 200 modular inverses each. It prints both lengths and costs side by side. To use a copy you downloaded yourself: `python3 compare.py <file>`. Zero dependencies.

## Cite

VerifyHash (2026). *NIST P-384 (secp384r1) scalar inversion (n - 2): a 418-operation addition chain (379 S + 39 M).* Zenodo. <https://doi.org/10.5281/zenodo.25073707>

## License

MIT License — free for use in cryptographic libraries with attribution.
