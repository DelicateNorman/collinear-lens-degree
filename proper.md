# No escape and the zero-mass fiber

**Boundedness.** For generic poles the complex solutions of the cleared system for $0\le\lambda\le1$ are uniformly bounded. Otherwise suppose along a sequence that $\|x\|\to\infty$, $x/\|x\|\to u\ne0$ (or exchange $x,y$). Put $I=\operatorname{supp}u$ and $J=\operatorname{supp}Bu$, both nonempty. Then $(By)_I\to0$ by decay at infinity. For $j\in J$, $|(Bx)_j|\to\infty$, so $y_j$ must tend to a pole after passage to a subsequence: off pole neighborhoods $P_j$ is bounded. This remains true for cleared equations at zero scale, which then force the pole itself.

For these index sets choose **in advance** a real vector $v$ supported in $I$ with $B^{\mathsf T}v$ supported in $J$ and nonzero. Here we take $B$ row-scaled to be symmetric; a real or imaginary part of $u$ shows the required space is nontrivial, independently of the poles. There are finitely many pairs of sets, so choose one such vector for each possible pair, not one per limit direction. Then $v^{\mathsf T}By\to0$ imposes a nontrivial real linear relation on the selected poles in $J$. Exclude all these finitely many hyperplanes.

**Choices at zero.** Write $[k]=\{1,\ldots,k\}$. At $\lambda=0$ take $S,T\subseteq[k]$. Pin $x_i$ to one pole for $i\notin S$ and $y_j$ to one pole for $j\notin T$, and require
$$
                          (By)_S=0,\qquad (Bx)_T=0.               \tag{2}
$$
These alternatives cover every root. Generically one must have $|S|=|T|$ and $B_{S,T}$ invertible, allowing the empty minor. Indeed a nonzero left null vector of $B_{S,T}$ forces, by the first condition, a nontrivial relation on the pinned $y$ values since the full rows are independent. Similarly for the transpose and $x$. Exclude one such relation for each deficient case and pole choice.

Thus the admissible systems give unique real solutions. A free coordinate cannot land on a pole or a pinned coordinate have its corresponding row zero: changing just that choice would give an excluded rectangular system. In particular no solution has been counted twice.
