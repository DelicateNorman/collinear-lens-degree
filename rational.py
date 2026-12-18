"""Unscaled ray coordinates and exact rational centered derivative bounds."""

from fractions import Fraction as R
import json


def data(k):
    if k == 2:
        A = [2291806, 6968766, 8851130]
        B = [1000000, 3133255]
        M = [41673385, 236596, 2940766]
        N = [24062188, 4930619]
        D = R(5556206, 10**6)
        lens = [
            [(R(a, 10**6), R(m, 10**6)) for a, m in zip(A, M)],
            [(R(b, 10**6), R(n, 10**6) / (D - 1)) for b, n in zip(B, N)],
        ]
        return lens, [0, 1 / (D - 1)]
    D = R(3481, 625)
    f = 1 / (D - 1)
    return [
        [(R("2.36"), 33), (R("8.2"), R("4.2"))],
        [(1, 33 * f), (R("8.2") / R("2.36"), R("4.2") * f)],
        [(-R("1e-10"), R("1e-20")), (R("1e-10"), R("1e-20"))],
    ], [0, f, R("1e-20")]


def invnorm(M):
    n = len(M)
    T = [list(r) + [R(i == j) for j in range(n)] for i, r in enumerate(M)]
    for j in range(n):
        k = next(k for k in range(j, n) if T[k][j])
        T[j], T[k] = T[k], T[j]
        T[j] = [t / R(T[j][j]) for t in T[j]]
        for k in range(n):
            if k != j:
                T[k] = [t - T[k][j] * s for t, s in zip(T[k], T[j])]
    assert all(row[:n] == [R(i == j) for j in range(n)] for i, row in enumerate(T))
    return max(sum(map(abs, row[n:])) for row in T)


def inspect(rows, k):
    r = R("1e-32")
    poles, eps = data(k)
    points = []
    for row in rows:
        x = [R(t, 10 ** (60 if i == 2 else 50)) for i, z in enumerate(row) for t in z]
        assert all(max(abs(x[j] - y[j]) for j in range(2)) > 2 * r for y in points)
        points.append(x)
        J = [[R(0)] * (2 * k) for _ in range(2 * k)]
        F = [R(0)] * (2 * k)
        L = 0
        for i in range(k):
            n = 2 * i
            for j in [n, n + 1]:
                J[j][j] = 1 + eps[i]
                if i:
                    J[j][j - 2] = -eps[i]
                if i < k - 1:
                    J[j][j + 2] = -1
                F[j] = sum(a * b for a, b in zip(x, J[j]))
            for a, m in poles[i]:
                u = x[n] - a
                v = x[n + 1]
                d = max(abs(u), abs(v)) - r
                assert d > 0
                L += 4 * m / d**3
                D = u * u + v * v
                for j, s in enumerate([u, v]):
                    F[n + j] -= m * s / D
                    J[n + j][n + j] -= m / D
                    for h, t in enumerate([u, v]):
                        J[n + j][n + h] += 2 * m * s * t / D**2
        K = invnorm(J)
        assert K * max(map(abs, F)) < r / 4
        assert K * r * L < R(1, 2)
    print(k, len(points), "unscaled rational checks passed")


if __name__ == "__main__":
    cert = json.load(open("roots.json"))
    for tag, n in [("32", 40), ("222", 155)]:
        assert len(cert[tag]) == n
        inspect(cert[tag], len(tag))
