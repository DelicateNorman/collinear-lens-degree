"""Fixed rational lenses. Each center coordinate is an integer divided by 10^50."""

import json
import sys
from fractions import Fraction as Q
from flint import acb, arb, arb_mat, ctx

ctx.prec = 300
R = arb(1) / 10**24
S = 10**50


def setup(kind):
    if kind == "32":
        a, b, c, e, m, n, mass3, p, q, d = map(
            Q,
            "2.291806 6.968766 8.851130 3.133255 41.673385 0.236596 2.940766 24.062188 4.930619 5.556206".split(),
        )
        return [[1, -1], [-1, d]], [[(a, m), (b, n), (c, mass3)], [(1, p), (e, q)]]
    assert kind == "222"
    h, b, t = Q(59, 25), Q(41, 5), Q(1, 10**10)
    d = h * h
    return [[1, -1, 0], [-1, d, -(d - 1) * t], [0, -t, 1 + t * t]], [
        [(h, 33), (b, Q(21, 5))],
        [(1, 33), (b / h, Q(21, 5))],
        [(-1, 1), (1, 1)],
    ]


def cv(t):
    return arb(t.numerator) / t.denominator


def evaluate(B, P, x):
    m = len(x)
    f = []
    J = arb_mat(2 * m, 2 * m)
    for i in range(m):
        v = sum(cv(b) * z for b, z in zip(B[i], x))
        s = acb(0)
        for a, w in P[i]:
            q = x[i].conjugate() - cv(a)
            assert abs(q) > 0
            v -= cv(w) / q
            s += cv(w) / (q * q)
        f.extend([v.real, v.imag])
        for j in range(m):
            for k in [0, 1]:
                J[2 * i + k, 2 * j + k] = cv(B[i][j])
        J[2 * i, 2 * i] += s.real
        J[2 * i + 1, 2 * i + 1] -= s.real
        J[2 * i, 2 * i + 1] = s.imag
        J[2 * i + 1, 2 * i] = s.imag
    return arb_mat([[u] for u in f]), J


def check(kind, data, goal):
    B, P = setup(kind)
    m = len(B)
    E = arb_mat([[int(i == j) for i in range(2 * m)] for j in range(2 * m)])
    assert len(data) == goal
    previous = []
    parity = [0, 0]
    real = 0
    for row in data:
        assert len(row) == m and all(type(x) is int and type(y) is int for x, y in row)
        c = [acb(arb(x) / S, arb(y) / S) for x, y in row]
        for z in previous:
            assert abs((c[0] - z).real) > 2 * R or abs((c[0] - z).imag) > 2 * R
        previous.append(c[0])
        if row[0][1] == 0:
            assert all(y == 0 for x, y in row)
            real += 1
        else:
            assert abs(c[0].imag) > R
        F, J = evaluate(B, P, c)
        A = J.inv()
        box = [z + acb(arb(0, R), arb(0, R)) for z in c]
        _, K = evaluate(B, P, box)
        diff = E - A * K
        step = A * F
        for i in range(2 * m):
            assert abs(step[i, 0]) < R / 4
            assert sum(abs(diff[i, j]) for j in range(2 * m)) < arb(1) / 2
        sign = J.det()
        assert sign > 0 or sign < 0
        parity[int(sign < 0)] += 1
    print(kind, "images", goal, "real", real, "full system +/-", parity)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    data = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "roots.json"))
    for kind, n in [("32", 40), ("222", 155)]:
        check(kind, data[kind], n)
