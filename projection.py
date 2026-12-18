"""Optional exact upper check for the *specific* 40-image lens, using Sturm."""

from flint import fmpq as Q, fmpq_poly, fmpq_mpoly_ctx


class Pair:
    def __init__(self, x, y=0):
        self.x, self.y = x, y

    def __add__(u, v):
        return Pair(u.x + v.x, u.y + v.y)

    def __sub__(u, v):
        return Pair(u.x - v.x, u.y - v.y)

    def __mul__(u, v):
        return Pair(u.x * v.x - u.y * v.y, u.x * v.y + u.y * v.x)

    def bar(u):
        return Pair(u.x, -u.y)


def resultant():
    H, V = fmpq_mpoly_ctx.get(("h", "v")).gens()
    z = Pair(H - 2 * V, V)
    a, b, c, e, m, n, l3, p, q, d = [
        Pair(Q(x, 10**6))
        for x in (
            2291806,
            6968766,
            8851130,
            3133255,
            41673385,
            236596,
            2940766,
            24062188,
            4930619,
            5556206,
        )
    ]
    X, Y, Z = [z.bar() - i for i in [a, b, c]]
    D = X * Y * Z
    W = z * D - m * Y * Z - n * X * Z - l3 * X * Y
    L = (W - D).bar()
    R = (W - e * D).bar()
    G = (d * W - z * D) * L * R - D * D.bar() * (p * R + q * L)
    assert G.x.degrees()[1] == 12 and G.y.degrees()[1] == 12
    h = G.x.resultant(G.y, "v")
    B = [Q(0)] * 63
    for (i, j), v in h.terms():
        assert not j
        B[i] = v
    return fmpq_poly(B).numer()


def sturm(a):
    b = a.derivative()
    signs = []
    while a:
        signs.append((int(a.degree()), 1 if a.leading_coefficient() > 0 else -1))
        if not b:
            break
        r = (-(fmpq_poly(a) % fmpq_poly(b))).numer()
        a, b = b, r // r.content() if r else r

    def flip(k):
        z = [s * k**d for d, s in signs]
        return sum(x != y for x, y in zip(z, z[1:]))

    return signs[0][0], signs[-1][0], flip(-1), flip(1)


if __name__ == "__main__":
    a, b, v, w = sturm(resultant())
    print("degrees", a, b, "variations", v, w, "real projections", v - w)
    assert (a, b, v - w) == (62, 0, 40)
