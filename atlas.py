"""Enumerate zero-mass degrees of real pole boxes. All signs use integers."""

from collections import Counter
from itertools import product, combinations_with_replacement
from bisect import bisect_left


def degrees(A, C, d=2):
    table = Counter()

    def ix(L, v, offset=0):
        j = bisect_left(L, v)
        if j < len(L) and L[j] == v:
            assert offset
            return j + int(offset > 0)
        assert not offset
        return j

    o = (ix(A, 0), ix(C, 0))
    table[o, o] += 1

    def p(a, b):
        return ix(A, a, b), ix([d * c for c in C], a)

    def s(c, b):
        return ix(A, c), ix(C, c, b)

    def w(a, c, b, r):
        return ix(A, a, b - r), ix(C, c, d * r - b)

    for a, b in product(A, repeat=2):
        table[p(a, b), p(b, a)] -= 1
    for c, r in product(C, repeat=2):
        table[s(c, r), s(r, c)] -= 1
    for a, c in product(A, C):
        u = ix(A, a, c), ix(C, a)
        v = ix(A, d * c), ix(C, c, a)
        table[u, v] -= 1
        table[v, u] -= 1
        for b, r in product(A, C):
            table[w(a, c, b, r), w(b, r, a, c)] += 1
    assert all(table[v, u] == k for (u, v), k in table.items())
    return table


def patterns(n):
    assert 1 <= n <= 3
    for C in [(10, 15), (10, 30), (-10, 10), (-15, -10), (-30, -10)]:
        cuts = sorted([0, *C, *(2 * c for c in C)])
        lo = [cuts[0] - 10] + cuts
        for ids in combinations_with_replacement(range(6), n):
            A = [lo[t] + i + 1 for i, t in enumerate(ids)]
            yield A, C, ids


def analyze(n):
    stats = Counter()
    rec = []
    for A, C, ids in patterns(n):
        T = degrees(A, C)
        gap = sum(abs(v) for (x, y), v in T.items() if x != y)
        diag = sum(max(abs(v) - 1, 0) for (x, y), v in T.items() if x == y)
        stats[gap, diag] += 1
        rec.append((gap + diag, A, C, ids, T))
    print(n, sorted(stats.items()))
    m = min(t[0] for t in rec)
    assert all(k[1] == 0 for k in stats)
    assert (m, sum(stats.values())) == {2: (2, 105), 3: (10, 280)}[n]
    for g, A, C, ids, T in rec:
        if g == m:
            print(g, A, C, ids, [(x, y, v) for (x, y), v in T.items() if x < y and v])


if __name__ == "__main__":
    for n in [2, 3]:
        analyze(n)
