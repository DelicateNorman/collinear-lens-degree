# Completeness check for the two-plane example

This extra check is not needed for the lower bound. It follows the projection method of [our earlier collinear path argument](https://github.com/DelicateNorman/collinear-lens-path/blob/f51820809d0120d351cf8115c835d8c78a1fa6d9/components.md), here with a different degree and inclination.

Use the two-plane data of p. 11. Let $z=h-2v+iv$, $w=h-2v-iv$, where $h,v$ are two real coordinates and $i$ denotes the imaginary unit. Set
$$
 D=\prod_{a\text{ on plane 1}}(w-a),\qquad
 Y=D(z-P_1(w)).
$$
Stars below conjugate coefficients while leaving $h,v$ fixed. Put $e=3.133255$, $p=24.062188$, $q=4.930619$. Define
$$
 L=Y^*-D^*,\qquad R=Y^*-eD^*,\qquad
 G=(dY-zD)LR-DD^*(pR+qL).
$$
The first equation forces the intermediate coordinate to be $Y/D$, and the second after scaling by $d-1$ and clearing denominators gives $G=0$. Thus all physical images give common real zeros of its two real polynomial parts. Extra roots would not hurt this upper check.

In **projection.py** eliminate $v$ by the resultant. Both polynomials have total degree at most 12 with constant nonzero degree-12 coefficients in $v$: the top term of $G$ is $(d-1)z^7 w^5$. This also explains why the slope one would be awkward: it cancels the leading real coefficient. At slope two both are nonzero. The resultant in $h$ has degree 62, the last nonzero Sturm remainder has degree zero and the sign variations at $-\infty,+\infty$ are $51,11$. Thus it is squarefree with 40 real roots.

Two different images with the same $h$ would give two distinct $v$-values, both common roots of the two specialized polynomials. Evaluations at the two values give independent annihilators of the image of the specialized Sylvester map. Corank at least two forces at least a double zero of its determinant, by constant basis change followed by expansion in the vanishing columns. This is excluded. The 40 physical images of p. 12 therefore exhaust this example.
