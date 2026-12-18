"""Combinatorial relaxation of possible order data in three planes."""

from itertools import combinations, product


def places(A, B, C, origin):
    # r*A lies strictly between 0 and A. Keep its cut among the four marks B and C.
    L = sorted(B + C)

    def options(x):
        return [
            u
            for u in range(5)
            if sum(t < min(origin, x) for t in L)
            <= u
            <= sum(t < max(origin, x) for t in L)
        ]

    for i, j in product(options(A[0]), options(A[1])):
        if i <= j:
            yield tuple(sum(L.index(t) < k for t in V) for k in [i, j] for V in [B, C])


def generate():
    for A in combinations(range(7), 2):
        for E in combinations([i for i in range(7) if i not in A], 2):
            for origin in range(7):
                if origin in A + E:
                    continue
                C = tuple(i for i in range(7) if i not in A + E and i != origin)
                for P, Q in product(places(A, E, C, origin), places(E, A, C, origin)):
                    opts = []
                    for i, j in product(range(2), repeat=2):
                        p = P[2 * i + 1]
                        q = Q[2 * j + 1]
                        a = sum(c < A[i] for c in C)
                        e = sum(c < E[j] for c in C)
                        # D lies between P and E, and also between A and Q.
                        opts.append(
                            range(
                                max(min(p, e), min(a, q)), min(max(p, e), max(a, q)) + 1
                            )
                        )
                    for D in product(*opts):
                        if D[0] <= min(D[1:3]) and max(D[1:3]) <= D[3]:
                            yield A, C, E, origin, P, Q, D


if __name__ == "__main__":
    print(sum(1 for w in generate()))
