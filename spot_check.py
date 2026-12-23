#!/usr/bin/env python3
"""
Exact-rational spot check for Theorem 1 of R5_dk5_note.tex.

WHAT THIS TESTS
  Over small F_2^n (n = 4, 5, 6), for sampled triples (A, B, C) satisfying
  mu(A) >= 2^-d, mu(B), mu(C) >= 2^-k and <mu_A * mu_B, mu_C> >= 1 + eps with
  eps in (0, 1], it checks by enumerating ALL linear subspaces V <= F_2^n
  (with exact Fraction arithmetic) that there exists a subspace V of
  codimension <= n on whose cosets mu_A has relative density >= 1 + 3*eps/20
  (Step 6's strict bound). It records the minimal such codimension r_min.

WHAT THIS DOES NOT TEST
  The theorem's codimension bound contains unspecified absolute constants
  (C_Ch, C_CS, c_0) and is asymptotic in d, k, log(2/eps). Small-group tests
  cannot verify that asymptotic constant. They can only catch gross statement
  or orientation errors. This script is NOT a proof of Theorem 1.

Includes negative controls confirming the checker rejects false claims.
"""
import math
import random
from fractions import Fraction

TARGET_NUM = 3   # strict increment 1 + (3/20)*eps, matching Step 6
TARGET_DEN = 20


def all_linear_subspaces_by_codim(n):
    """All linear subspaces of F_2^n grouped by codimension."""
    N = 1 << n
    seen = {frozenset([0])}
    subs = [frozenset([0])]
    layer = [frozenset([0])]
    vecs = list(range(1, N))
    for _ in range(1, n + 1):
        nxt = []
        for S in layer:
            for v in vecs:
                if v not in S:
                    S2 = frozenset(x ^ v for x in S) | S
                    if S2 not in seen:
                        seen.add(S2)
                        nxt.append(S2)
        subs.extend(nxt)
        layer = nxt
    by_codim = {}
    for S in subs:
        dim = len(S).bit_length() - 1
        by_codim.setdefault(n - dim, []).append(S)
    return by_codim


def cosets_of_in(V, universe):
    unseen = set(universe)
    out = []
    Vl = list(V)
    while unseen:
        x = next(iter(unseen))
        C = frozenset(x ^ v for v in Vl)
        out.append(C)
        unseen -= C
    return out


def max_relative_density_by_codim(A, n, by_codim, coset_cache):
    """Exact max over affine subspaces of codim <= r of relative density of A."""
    N = 1 << n
    best = {}
    running_max = Fraction(0)
    for cd in sorted(by_codim):
        local_best = running_max
        for S in by_codim[cd]:
            for cos in coset_cache[id(S)]:
                cnt = sum(1 for x in cos if x in A)
                rel = Fraction(cnt, len(cos)) / Fraction(len(A), N)
                if rel > local_best:
                    local_best = rel
        running_max = local_best
        best[cd] = running_max
    return best


def check_instance(A, B, C, n, by_codim, coset_cache):
    """Return (eps, r_min_strict, r_min_eighth) using exact rational arithmetic, or None."""
    N = 1 << n
    fA = Fraction(N, len(A))
    fB = Fraction(N, len(B))
    fC = Fraction(N, len(C))
    phi = [Fraction(0)] * N
    for x in range(N):
        cnt = sum(1 for y in A if (x ^ y) in B)
        phi[x] = Fraction(cnt) * fA * fB / N
    inner = sum((phi[x] * fC for x in C), Fraction(0)) / N
    eps = min(Fraction(1), inner - 1)
    if eps <= 0:
        return None
    target_strict = 1 + Fraction(TARGET_NUM, TARGET_DEN) * eps
    target_eighth = 1 + eps / 8
    rel_by_cd = max_relative_density_by_codim(A, n, by_codim, coset_cache)
    r_strict = next(cd for cd in sorted(rel_by_cd) if rel_by_cd[cd] >= target_strict)
    r_eighth = next(cd for cd in sorted(rel_by_cd) if rel_by_cd[cd] >= target_eighth)
    assert r_eighth <= r_strict, "monotonicity violation"
    return eps, r_strict, r_eighth


def main():
    rng = random.Random(20261222)
    summary = []
    for n in (4, 5, 6):
        N = 1 << n
        by_codim = all_linear_subspaces_by_codim(n)
        all_subs = [S for cd in by_codim for S in by_codim[cd]]
        coset_cache = {id(S): cosets_of_in(S, range(N)) for S in all_subs}

        tested = 0
        max_r_strict = 0
        stress_tested = 0

        for trial in range(700):
            d = rng.choice((1, 2, 3))
            k = rng.choice((1, 2, 3))
            if trial % 2 == 0:
                W_choices = by_codim.get(k, [frozenset([0])])
                W = rng.choice(W_choices)
                W_cosets = coset_cache[id(W)]
                Vcos = rng.choice(W_cosets)
                base_p = 2.0 ** (-d)
                p_in = min(1.0, base_p * 2.5)
                p_out = min(base_p * 0.2, (1.0 - p_in * (len(Vcos) / N)) / max(1e-9, 1 - len(Vcos) / N))
                p_out = max(0.0, min(base_p, p_out))
                A = frozenset(x for x in range(N) if rng.random() < (p_in if x in Vcos else p_out))
                if not A:
                    A = frozenset(rng.sample(range(N), max(1, N // (2 ** d))))
                minA = N // (2 ** d)
                if len(A) < minA:
                    extra = rng.sample([x for x in range(N) if x not in A], minA - len(A))
                    A = A | frozenset(extra)
                B, C = W, W
                stress_tested += 1
            else:
                minA, minB, minC = N // (2 ** d), N // (2 ** k), N // (2 ** k)
                A = frozenset(rng.sample(range(N), minA + rng.randint(0, max(0, N // 4))))
                B = frozenset(rng.sample(range(N), minB + rng.randint(0, max(0, N // 4))))
                C = frozenset(rng.sample(range(N), minC + rng.randint(0, max(0, N // 4))))
            assert Fraction(len(A), N) >= Fraction(1, 2 ** d)
            assert Fraction(len(B), N) >= Fraction(1, 2 ** k)
            assert Fraction(len(C), N) >= Fraction(1, 2 ** k)
            res = check_instance(A, B, C, n, by_codim, coset_cache)
            if res is not None:
                _, rs, _ = res
                tested += 1
                if rs > max_r_strict:
                    max_r_strict = rs

        A_full = frozenset(range(N))
        rel_full = max_relative_density_by_codim(A_full, n, by_codim, coset_cache)
        assert all(rel_full[cd] == 1 for cd in rel_full), "negative control 1 failed"
        max_rel_overall = rel_full[n]
        assert not (max_rel_overall >= Fraction(5, 4)), "negative control 2 failed"

        summary.append((n, tested, stress_tested, max_r_strict))
        print(f"n={n}: {tested} qualifying triples (of 700 sampled; {stress_tested} adversarial W-subspace stress cases); "
              f"max minimal codim achieving strict 1+3*eps/20 = {max_r_strict}")

    print(f"SPOT_CHECK_PASS: all {sum(s[1] for s in summary)} qualifying instances satisfied the strict "
          f"1+3*eps/20 subspace increment by exhaustive enumeration of linear subspaces and cosets "
          f"in exact Fraction arithmetic; negative controls passed. NOT a proof of asymptotic codim.")


if __name__ == "__main__":
    main()
