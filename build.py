"""Optional generation. The certificate checks do not use these seeds."""

from verify import setup, S
from mpmath import mp
from scipy.optimize import brentq
import json

mp.dps = 85
H = [
    [-6.7636066719, 0.0],
    [-3.4895242656, 0.0],
    [-2.8724354829, 0.0],
    [5.9265646601, 0.0],
    [6.9131705731, 0.0],
    [7.1387924088, 0.0],
    [9.0003304963, 0.0],
    [9.8908484544, 0.0],
    [10.4104360988, 0.0],
    [2.1820375239, 5.5449500527],
    [3.2281616417, 5.2856307423],
    [4.9386717922, 4.3684433302],
    [6.1978208769, 2.8680911962],
    [5.9093502129, 4.8070436366],
    [6.4907187955, 1.7654604359],
    [7.005064021, 0.8207753158],
    [8.1443881013, 2.6309241614],
    [8.5854866647, 2.7571743812],
    [9.3102948839, 1.6510256691],
    [9.9377401065, 1.3512784007],
]
T = [
    [7.893970396361, 0.6772749645852],
    [6.994707765082, 0.8665978930008],
    [9.587134777748, 1.515359163864],
    [6.801834468462, 3.165040414142],
    [6.707824790056, 0.2535513223262],
    [3.788916616214, 6.121578980436],
    [9.066628271265, 1.949540253248],
    [9.517447094143, 2.045688523282],
    [10.0066639884, 1.522385745123],
    [6.911554947032, 0.05922642947454],
    [5.760789153878, 5.48743173192],
    [6.909549119869, 0.5916486818713],
    [5.405248188421, 4.925929283442],
    [4.521321191927, 5.56875056465],
]


def cv(t):
    return mp.mpf(t.numerator) / t.denominator


def roots(kind):
    B, P = setup(kind)

    def f(x, i):
        return sum(cv(b) / (mp.conj(x) - cv(a)) for a, b in P[i])

    if kind == "32":

        def y(x):
            return x - sum(float(b) / (x - float(a)) for a, b in P[0])

        def r(x):
            return (
                float(B[1][1]) * y(x)
                - x
                - sum(float(b) / (y(x) - float(a)) for a, b in P[1])
            )

        g = [-100] + [float(a) for a, b in P[0]] + [100]
        seed = list(T)
        for a, b in zip(g, g[1:]):
            h = (
                [a]
                + [
                    brentq(lambda x: y(x) - float(t), a + 1e-9, b - 1e-9)
                    for t, _ in P[1]
                ]
                + [b]
            )
            for lft, rgt in zip(h, h[1:]):
                seed.append([brentq(r, lft + 1e-11, rgt - 1e-11), 0])
        extra = [[]]
    else:
        seed = list(H)
        extra = [[mp.mpc(x)] for x in (0, 1j, -1j, mp.sqrt(3), -mp.sqrt(3))]

    def eq(*args):
        z = [mp.mpc(x, y) for x, y in zip(args[::2], args[1::2])]
        F = [
            sum(cv(b) * v for b, v in zip(row, z)) - f(z[i], i)
            for i, row in enumerate(B)
        ]
        return [t for w in F for t in [w.real, w.imag]]

    cert = []
    for a, b in seed + [[a, -b] for a, b in seed if b]:
        z = mp.mpc(a, b)
        for end in extra:
            x = [z, z - f(z, 0)] + end
            sol = list(
                mp.findroot(
                    eq,
                    tuple(q for j in x for q in [j.real, j.imag]),
                    tol=mp.mpf("1e-67"),
                )
            )
            cert.append(
                [
                    [int(mp.nint(u * S)), int(mp.nint(v * S))]
                    for u, v in zip(sol[::2], sol[1::2])
                ]
            )
    return cert


if __name__ == "__main__":
    data = {k: roots(k) for k in ["32", "222"]}
    with open("roots.json", "w") as f:
        json.dump(data, f, separators=(",", ":"))
    print({k: len(t) for k, t in data.items()})
