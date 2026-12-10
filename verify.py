#!/usr/bin/env python3
"""Zero-dependency verifier for NIST P-384 (secp384r1) Scalar Inversion (418 ops = 379S + 39M).
Author: VerifyHash (https://verifyhash.com)"""
import os, re, random

N = 0xffffffffffffffffffffffffffffffffffffffffffffffffc7634d81f4372ddf581a0db248b0a77aecec196accc52973
E = N - 2

def main():
    d = os.path.dirname(os.path.abspath(__file__))
    acc_path = os.path.join(d, "p384_scalar_inv_379s_39m.acc")
    steps_path = os.path.join(d, "chain_steps.txt")
    ac_path = os.path.join(d, "p384-scalar-inverse-418.txt")

    # 1. Verify .acc
    ops = []; ret_var = None
    with open(acc_path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("//") or line == "x = 1": continue
            if line.startswith("return "): ret_var = line.split()[1]; continue
            lhs, rhs = [s.strip() for s in line.split("=")]
            m = re.match(r"double\((\w+)\)", rhs)
            if m: ops.append((lhs, "dbl", m.group(1), None, 1)); continue
            m = re.match(r"shift\((\w+),\s*(\d+)\)", rhs)
            if m: ops.append((lhs, "sh", m.group(1), None, int(m.group(2)))); continue
            m = re.match(r"add\(shift\((\w+),\s*(\d+)\),\s*(\w+)\)", rhs)
            if m: ops.append((lhs, "shadd", m.group(1), m.group(3), int(m.group(2)))); continue
            m = re.match(r"add\((\w+),\s*(\w+)\)", rhs)
            if m: ops.append((lhs, "add", m.group(1), m.group(2), 0)); continue
            raise ValueError(line)
    env = {"x": 1}; nS = 0; nM = 0
    for lhs, kind, a, b, s in ops:
        if kind == "dbl": env[lhs] = env[a] * 2; nS += 1
        elif kind == "sh": env[lhs] = env[a] << s; nS += s
        elif kind == "add": env[lhs] = env[a] + env[b]; nM += 1
        elif kind == "shadd": env[lhs] = (env[a] << s) + env[b]; nS += s; nM += 1
    assert env[ret_var] == E and nS == 379 and nM == 39

    rng = random.Random(3842026)
    for _ in range(100):
        base = rng.randrange(2, N - 1)
        fenv = {"x": base}
        for lhs, kind, a, b, s in ops:
            if kind == "dbl": fenv[lhs] = (fenv[a] * fenv[a]) % N
            elif kind == "sh":
                v = fenv[a]
                for _k in range(s): v = (v * v) % N
                fenv[lhs] = v
            elif kind == "add": fenv[lhs] = (fenv[a] * fenv[b]) % N
            elif kind == "shadd":
                v = fenv[a]
                for _k in range(s): v = (v * v) % N
                fenv[lhs] = (v * fenv[b]) % N
        assert (fenv[ret_var] * base) % N == 1
    print(f"[PASS] Verified p384_scalar_inv_379s_39m.acc: {nS+nM} ops = {nS} S + {nM} M | 0.80={0.8*nS+nM:.2f} | 0.92={0.92*nS+nM:.2f} | 100/100 modular inverses exact")

    # 2. Verify chain_steps.txt
    vals = [1]; sS = 0; sM = 0
    with open(steps_path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"): continue
            k, i, j = [int(x) for x in line.split()]
            assert k == len(vals) and 0 <= i < k and 0 <= j < k
            if i == j: sS += 1
            else: sM += 1
            vals.append(vals[i] + vals[j])
    assert vals[-1] == E and sS == 379 and sM == 39
    print(f"[PASS] Verified chain_steps.txt: {sS+sM} steps ({sS} S + {sM} M) == n - 2")

    # 3. Verify additionchains.com one-integer-per-line format
    ac_vals = [int(l.strip()) for l in open(ac_path) if l.strip()]
    assert ac_vals[0] == 1 and ac_vals[-1] == E and len(ac_vals) == 419
    seen = {1}; aS = 0; aM = 0
    for idx in range(1, len(ac_vals)):
        v = ac_vals[idx]
        assert v > ac_vals[idx - 1]
        if (v & 1) == 0 and (v >> 1) in seen: aS += 1
        else:
            ok = False
            for prev in ac_vals[:idx]:
                if (v - prev) in seen: ok = True; break
            assert ok, f"Invalid step at line {idx+1}"
            aM += 1
        seen.add(v)
    assert aS == 379 and aM == 39
    print(f"[PASS] Verified p384-scalar-inverse-418.txt: 418 steps ({aS} S + {aM} M), strictly increasing == n - 2")

if __name__ == "__main__":
    main()
