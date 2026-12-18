# Following real degree in each box

At zero scale the cleared Jacobian is invertible. A pinned equation differentiates only its pole factor with a nonzero multiplier; the free rows against free variables give the two invertible cross minors times nonzero row factors. Thus all roots persist uniquely, as real simple roots, for small positive $\lambda$. By boundedness there are no others for sufficiently small $\lambda$, since an extra sequence would limit to one of the zero-scale roots.

Call the products of open intervals obtained by cutting each coordinate line at its poles **boxes**. To locate a small positive root of (1), keep each free coordinate in the interval containing its limit. A pinned $x_i$ at $a$ enters the interval immediately to its right exactly when the limiting $(By)_i$ is positive. Indeed
$$
         x_i-a=\frac{\lambda m}{(By)_i+O(\lambda)}
$$
with $m>0$ its residue and $(By)_i$ evaluated on the moving solution. Use $(Bx)_j$ for pinned $y_j$.

Compute orientation in the **uncleared** system $(By-\lambda P(x),Bx-\lambda P(y))$, with coordinates ordered $x,y$. The diagonal terms $-\lambda P_i'$ are positive, tending to infinity at pinned entries and to zero at free entries. Divide each pinned row by its own diagonal term. In the limit those rows are coordinate rows, so the sign is that of
$$
 \det\begin{pmatrix}0&B_{S,T}\\B_{T,S}&0\end{pmatrix}
       =(-1)^{|S|}\det(B_{S,T})^2
$$
for the symmetric row normalization. Positive rescaling does not affect the sign.

For each ordered box pair $(U,V)$ let $d_{UV}$ be the sum of these signs over roots entering $U\times V$. It is the Brouwer degree there at scale one. Indeed, from any sufficiently small fixed positive scale to one, all real roots stay in a compact set away from the poles by p. 3 and clearance. Truncate the intervals outside this set and slightly inside finite endpoints. Homotopy invariance applies with no boundary zeros. This also covers empty boxes and collisions along the deformation; one need not continue individual roots through singularities.

Here and below we use the properties of Brouwer degree in [Benevieri et al., §§2–3, including Sard's lemma and Theorem 3.9](https://arxiv.org/abs/2304.06463v1): invariance with the boundary avoiding the target, local constancy in the target off the boundary image, and signed counting at regular values.
