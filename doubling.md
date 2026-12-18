# Doubling the ray equations

Let $B$ be the tridiagonal matrix with diagonal $1+\epsilon_i$, superdiagonal $-1$ and subdiagonal $-\epsilon_i$ in row $i$. It is invertible: its successive leading principal determinants are one by the tridiagonal recurrence. Positive row scaling makes $B$ symmetric positive definite: choose scales $\rho_{i-1}=\epsilon_i\rho_i$ and use the leading minors. We may also rescale each coordinate positively, moving its poles by the same change of units. Such row and coordinate scalings keep the masses positive.

Double the variables to $x,y\in\mathbb C^k$. Write $P(x)_i=P_i(x_i)$ and use a common mass scale $\lambda$:
$$
            By=\lambda P(x),\qquad Bx=\lambda P(y).             \tag{1}
$$
For $\lambda=1$ the physical slice is $y=\bar x$ with $x=z$. Real solutions with $x\ne y$ will be called ghosts. Clear each equation on the left block by $D_i(x_i)=\prod_\nu(x_i-a_{i\nu})$ and similarly on the right by $D_i(y_i)$. For positive $\lambda$ this introduces no finite roots at poles: $(D_i P_i)(a_{i\nu})\ne0$.

**Regular images give simple complex zeros.** In real variables the first $k-1$ equations of the recursion solve successively for $z_2,\ldots,z_k$ with invertible blocks. The remaining two-real-variable Jacobian is the source derivative, so regularity implies nonsingularity of the full real system. Its complexification, in the variables $x=u+iv,\ y=u-iv$ with the corresponding invertible row change, is (1). Row clearance at a zero preserves rank. Distinct images stay distinct because the initial position is retained.

**Generic poles suffice.** For fixed $B$ we will exclude only finitely many proper real hyperplanes of pole positions, and may also require the poles within each plane to be distinct and sorted. Any finite list of regular images persists in disjoint neighborhoods under sufficiently small real perturbations of the poles by the implicit function theorem. A uniform bound for generic poles therefore holds even at exceptional positions. We do not assume that every other solution is simple.
