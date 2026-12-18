"""Independent three-plane atlas using exact symbolic elimination and signed predicates."""

from itertools import combinations, product, permutations
from collections import Counter
import sympy as sy

u, v = sy.symbols("u v")
a, b, c, e, r, s = Z = sy.symbols("a b c e r s")
R = sy.Matrix([[1, -1, 0], [-u, 1 + u + v, -v], [0, -1, 1]])
w = 1 + u + v


def forms():
    for i, j in combinations(range(7), 2):
        yield (Z + (0,))[i] - (Z + (0,))[j]
    for x in (a, b):
        for y in (r, s, c, e):
            yield u * x - (1 + u) * y
    for z in (r, s):
        for y in (a, b, c, e):
            yield v * z - (1 + v) * y
    for x, z, y in product((a, b), (r, s), (c, e)):
        yield u * x + v * z - w * y


def sign(p):
    c = sy.Poly(p, u, v).coeffs()
    if all(z > 0 for z in c):
        return 1
    if all(z < 0 for z in c):
        return -1
    raise ValueError(p)


def classify(f):
    f = sy.cancel(f)
    for i, g in enumerate(forms()):
        if f.free_symbols.intersection(Z) != g.free_symbols.intersection(Z):
            continue
        p, q = sy.fraction(sy.cancel(f / g))
        if (p.free_symbols | q.free_symbols).intersection(Z):
            continue
        return (i + 1) * sign(p) * sign(q)
    raise ValueError(f)


def model():
    V = {}
    for n in range(4):
        for S, T in product(combinations(range(3), n), repeat=2):
            U = [i for i in range(3) if i not in S]
            M = sy.eye(3)[U, :].col_join(R[list(T), :])
            if M.det() == 0:
                continue
            inv = M.inv()
            rows = []
            for indices in product(range(2), repeat=len(U)):
                H = [Z[2 * i + j] for i, j in zip(U, indices)] + [0] * n
                point = inv * sy.Matrix(H)
                D = R * point
                B = []
                for i in S:
                    for j in range(2):
                        B.append((classify(point[i] - Z[2 * i + j]), 3**i))
                # Coordinate i: add the count of smaller poles for free entries;
                # for pinned ones use the sign tests of the *other* vertex.
                K = [(classify(D[t]), 3**t) for t in range(3) if t not in T]
                rows.append((sum(j * 3**i for i, j in zip(U, indices)), B, K))
            V[S, T] = rows
    assert len(V) == 18 and sum(map(len, V.values())) == 55
    pairs = []
    for (S, T), rows in V.items():
        for A, B in product(rows, V[T, S]):
            pairs.append((A, B, (-1) ** len(S)))
    assert len(pairs) == 213
    return pairs


def assignments():
    from itertools import combinations_with_replacement as multi

    Ds = [
        t
        for t in product(range(3), repeat=4)
        if t[0] <= t[1] <= t[3] and t[0] <= t[2] <= t[3]
    ]
    for L in permutations(range(7)):
        a, b, c, e, r, s, o = L
        if not (a < b and c < e and r < s):
            continue

        def extras(A, B):
            return {
                tuple(h > k for h in (x, y) for k in B + (c, e))
                for x, y in multi([i + 0.5 for i in range(6)], 2)
                if (x - o) * (x - A[0]) < 0 and (y - o) * (y - A[1]) < 0
            }

        base = [L[i] > L[j] for i, j in combinations(range(7), 2)]
        for P, Q in product(extras((a, b), (r, s)), extras((r, s), (a, b))):
            for t in Ds:
                D = [h > j for h in t for j in (0, 1)]
                for i, k, j in product(range(2), repeat=3):
                    d = D[4 * i + 2 * k + j]
                    if d != P[4 * i + 2 + j] and d != (L[4 + k] > L[2 + j]):
                        break
                    if d != Q[4 * k + 2 + j] and d != (L[i] > L[2 + j]):
                        break
                else:
                    yield [False] + base + list(P) + list(Q) + D


def evaluate(compare=True):
    if compare:
        from cell3 import compute
        from words3 import generate

        other = set(generate())
    pairs = model()
    # Collect tests once, independently of the input signs.
    off = {}

    def slot(a, b):
        key = a[0], tuple(a[1] + b[2])
        if key not in off:
            off[key] = len(off)
        return off[key]

    pairs = [(slot(a, b), slot(b, a), s) for a, b, s in pairs]
    hist = Counter()
    for signs in assignments():
        flags = signs + [not y for y in signs[:0:-1]]
        cell = [n + sum(t for i, t in tests if flags[i]) for n, tests in off]
        vals = [0] * 729
        for j, k, s in pairs:
            vals[27 * cell[j] + cell[k]] += s
        assert sum(vals) == -13
        if compare:
            # Translate the independent predicates to the hand-coded format.
            base = signs[1:22]
            rank = [0] * 7
            for k, (i, j) in enumerate(combinations(range(7), 2)):
                rank[i if base[k] else j] += 1

            def blocks(n):
                return tuple(
                    int(signs[t]) + int(signs[t + 1]) for t in range(n, n + 8, 2)
                )

            w = (
                tuple(rank[:2]),
                tuple(rank[2:4]),
                tuple(rank[4:6]),
                rank[6],
                blocks(22),
                blocks(30),
                blocks(38),
            )
            other.remove(w)
            table = compute(w, True)

            def back(x):
                return x // 9 + (x // 3 % 3) * 3 + (x % 3) * 9

            for (a, b), n in table.items():
                i, j = back(a), back(b)
                assert vals[27 * i + j] == vals[27 * j + i] == n
            assert sum(abs(n) * (1 + (a != b)) for (a, b), n in table.items()) == sum(
                map(abs, vals)
            )
        hist[sum(map(abs, vals)) - sum(map(abs, vals[::28]))] += 1
    if compare:
        assert not other
    print(
        "symbolic relaxation",
        sum(hist.values()),
        len(hist),
        min(hist),
        hist[min(hist)],
        max(hist),
        flush=True,
    )
    return hist


if __name__ == "__main__":
    hist = evaluate()
    assert min(hist) == 24 and hist[24] == 48 and sum(hist.values()) == 40330
