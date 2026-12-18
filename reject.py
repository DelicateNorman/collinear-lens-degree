"""Damage both solution lists. All changes must be detected."""

from copy import deepcopy
import json
from verify import check, S

if not __debug__:
    raise RuntimeError("enable assertions")
data = json.load(open("roots.json"))
for title in ("32", "222"):
    src = data[title]
    n = len(src)
    cases = [src[1:], src + [src[-1]], [src[1]] + src[1:]]
    for j in range(len(src[0])):
        for k in (0, 1):
            D = deepcopy(src)
            D[0][j][k] += S // 10**15
            cases.append(D)
    for arg in cases:
        try:
            check(title, arg, n)
        except AssertionError:
            continue
        raise ValueError(title)
    print(title, len(cases), "damaged lists rejected")
