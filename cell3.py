"""Signed degrees from the zero mass vertices. Slots: left, middle, right."""

from itertools import product
from collections import Counter
from words3 import generate


def compute(w, full=False):
    A, C, E, origin, P, Q, D = w
    # Vertex: interval indices (or lower indices for pins), bit vector of positive rows.
    V = {}

    def add(i, j, t, r):
        V.setdefault((i, j), []).append(
            (
                sum(x * y for x, y in zip(t, (9, 3, 1))),
                sum(int(x) * y for x, y in zip(r, (9, 3, 1))),
            )
        )

    add(7, 7, tuple(sum(v < origin for v in U) for U in [A, C, E]), (0, 0, 0))
    for i, j, k in product(range(2), repeat=3):
        add(0, 0, (i, j, k), (A[i] > C[j], j >= D[2 * i + k], E[k] > C[j]))
    for i, k in product(range(2), repeat=2):
        add(2, 2, (i, D[2 * i + k], k), (i >= Q[2 * k], 0, k >= P[2 * i]))
    for flip in [False, True]:
        if flip:
            A, E, P, Q, D = E, A, Q, P, (D[0], D[2], D[1], D[3])

        def put(u, v, t, r):
            def rev(x):
                return (x & 2) + ((x & 1) << 2) + (x >> 2)

            if flip:
                add(rev(u), rev(v), t[::-1], r[::-1])
            else:
                add(u, v, t, r)

        for j, k in product(range(2), repeat=2):
            c, e = C[j], E[k]
            put(1, 1, (sum(a < c for a in A), j, k), (0, j >= Q[2 * k + 1], e > c))
            put(
                1,
                2,
                (sum(j >= D[2 * i + k] for i in range(2)), j, k),
                (j >= Q[2 * k + 1], 0, e > c),
            )
        for i, k in product(range(2), repeat=2):
            put(2, 1, (i, sum(c < A[i] for c in C), k), (0, i >= Q[2 * k], E[k] > A[i]))
        for i in range(2):
            a = A[i]
            c = C[i]
            put(6, 6, (i, P[2 * i + 1], P[2 * i]), (a > origin, 0, 0))
            put(
                6,
                5,
                (i, sum(t < a for t in C), sum(t < a for t in E)),
                (0, a > origin, 0),
            )
            put(
                6,
                3,
                (i, sum(t < a for t in C), sum(i >= Q[2 * k] for k in range(2))),
                (0, 0, a > origin),
            )
            put(
                5,
                6,
                (sum(i >= P[2 * k + 1] for k in range(2)), i, sum(t < c for t in E)),
                (c > origin, 0, 0),
            )
            if not flip:
                put(
                    5,
                    5,
                    (sum(t < c for t in A), i, sum(t < c for t in E)),
                    (0, c > origin, 0),
                )
    T = {}
    for (s, r), L in V.items():
        if s > r:
            continue
        v = (-1) ** s.bit_count()
        for i, (x, f) in enumerate(L):
            for j, (y, g) in enumerate(V[r, s]):
                if s == r and j < i:
                    continue
                u = x + g
                t = y + f
                if u > t:
                    u, t = t, u
                if u == t and (s != r or i != j):
                    v0 = v * 2
                else:
                    v0 = v
                T[u, t] = T.get((u, t), 0) + v0
    if full:
        return T
    return 2 * sum(abs(v) for (x, y), v in T.items() if x != y)


if __name__ == "__main__":
    counts = Counter()
    best = 999
    for w in generate():
        loss = compute(w)
        counts[loss] += 1
        best = min(best, loss)
    print(
        "total",
        sum(counts.values()),
        "min",
        best,
        "multiplicity",
        counts[best],
        "max",
        max(counts),
    )
    print("loss frequencies", sorted(counts.items()))
    assert sum(counts.values()) == 40330 and best == 24 and counts[best] == 48
