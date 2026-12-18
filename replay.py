"""Independently generate the (3,2) order types and solve all zero mass linear systems."""

from itertools import product, combinations
from fractions import Fraction as F
from collections import Counter
from atlas import degrees


def inverse(M, rhs):
    rows = [[F(v) for v in row + [b]] for row, b in zip(M, rhs)]
    for j in range(len(M)):
        i = next((i for i in range(j, len(M)) if rows[i][j]), None)
        if i is None:
            return None
        rows[i], rows[j] = rows[j], rows[i]
        rows[j] = [x / rows[j][j] for x in rows[j]]
        for k, row in enumerate(rows):
            if k != j:
                rows[k] = [x - row[j] * y for x, y in zip(row, rows[j])]
    return [row[-1] for row in rows]


def determinant(L):
    if len(L) == 1:
        return L[0][0]
    return sum(
        (-1) ** j * y * determinant([row[:j] + row[j + 1 :] for row in L[1:]])
        for j, y in enumerate(L[0])
        if y
    )


def replay(A, C, d):
    E = [[int(i == j) for j in range(4)] for i in range(4)]
    R = [[0, 0, 1, -1], [0, 0, -1, d], [1, -1, 0, 0], [-1, d, 0, 0]]
    poles = [A, C, A, C]
    T = Counter()
    n = 0
    for pin in product(*[[None, *p] for p in poles]):
        if pin[:2].count(None) != pin[2:].count(None):
            continue
        J = [R[i] if pin[i] is None else E[i] for i in range(4)]
        z = inverse(J, [a or 0 for a in pin])
        assert z is not None
        r = [sum(a * b for a, b in zip(row, z)) for row in R]
        for i in range(4):
            if pin[i] is None:
                assert z[i] not in poles[i] and r[i] == 0
            else:
                assert r[i] and z[i] == pin[i]
        cell = tuple(
            sum(t < z[i] or (t == z[i] and r[i] > 0) for t in p)
            for i, p in enumerate(poles)
        )
        T[cell[:2], cell[2:]] += 1 if determinant(J) > 0 else -1
        n += 1
    assert n == 62
    return T


def words():
    # Enumerate integer coordinates without preassigning secondary ordering types.
    found = {}
    for c, e in combinations([-35, -20, -5, 5, 20, 35], 2):
        for a in combinations(
            sorted({t + v for t in (0, c, e, 3 * c, 3 * e, -120) for v in [1, 2, 3]}), 3
        ):
            labels = (*a, c, e, 3 * c, 3 * e, 0)
            key = tuple(sorted(range(8), key=labels.__getitem__))
            found[key] = (a, (c, e))
    return found


if __name__ == "__main__":
    W = words()
    assert len(W) == 280
    S = Counter()
    for order, (A, C) in W.items():
        T = replay(A, C, 3)
        assert T == degrees(A, C, 3)
        assert sum(T.values()) == 12
        gap = sum(abs(z) for (x, y), z in T.items() if x != y)
        S[gap] += 1
        if gap == 10:
            print("minimum", order, A, C)
    print("ordered loss", sorted(S.items()))
    assert min(S) == 10 and S[10] == 4
