# Two checks of all 195 images

The certificate **roots.json** stores each coordinate as two integers divided by $10^{50}$, with the third ray, when present, in units of $t$ (so it stores $w$). Use real coordinate maximum norms and the induced matrix norm. Both checks verify pole avoidance on the closed boxes and disjointness already in the first coordinate plane.

**Ball arithmetic.** For **verify.py** multiply the second row by $d-1$, use the scaled third ray if present and divide that row by $t$. At each center $c$ let $A=F'(c)^{-1}$ for this full system. With radius $r=10^{-24}$ verify
$$
   \|A F(c)\|_\infty<r/4,\qquad
   \sup_{\|x-c\|_\infty\le r}\|I-A F'(x)\|_\infty<1/2.
$$
The interval derivative uses the term $m\,\bar h/(\bar z-a)^2$ on an increment $h$. The inequalities ensure that $x\mapsto x-AF(x)$ contracts the closed box into itself. Thus each box contains a unique zero with invertible derivative. Real centers give real images by reflection and uniqueness. Non-axial centers have first-plane imaginary intervals avoiding zero.

**Exact rational calculation.** In **rational.py** restore the coordinates and equations on p. 1, enter the data separately and use $r=10^{-32}$. Form $F'(c)$ instead with the real two-vector derivative of $-m u/|u|^2$ at displacement $u$. Compute $K=\|F'(c)^{-1}\|_\infty$ by rational elimination. For each pole take $b=\|u\|_\infty-r>0$ at its center displacement and put
$$
                L=\sum_{\text{all poles}}4m/b^3.
$$
The derivative varies by at most $r L$ in the box: each inverse-square coefficient changes by at most $2m\sqrt2\,r/b^3$ by integration on a straight segment. Conversion to a real block row sum costs at most $\sqrt2$. The tests $K\|F(c)\|_\infty<r/4$ and $K r L<1/2$ give the same contraction argument.

These checks establish existence for the two finite lenses. The bounds above the examples come from the separate degree argument. Sharpness for each profile remains open here.
