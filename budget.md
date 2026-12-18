# Charging nonphysical solutions

Put
$$
 C=\sum_{\substack{|S|=|T|\\\det B_{S,T}\ne0}}
            \prod_{i\notin S}g_i\prod_{j\notin T}g_j,
 \qquad
 L=\sum_{U\ne V}|d_{UV}|.
$$
The summands of $C$ count independent pole choices on the two copies. Thus $C$ is exactly the complex count at zero scale. **For each generic arrangement the number of regular physical images is at most $C-L$.**

Here is the multiplicity argument. On a sufficiently large complex ball consider the cleared system as a map of real dimension $4k$. Its Brouwer degree at zero is $C$: all roots at scale zero are simple, a nonsingular holomorphic Jacobian gives positive real orientation, and the boundary stays zero-free from scale zero to one by p. 3. Enlarge the ball if necessary to contain all the truncated boxes on p. 4.

At scale one the cleared system on each truncated real box pair has real degree $\pm d_{UV}$. Multiplication of rows by the clearing factors changes signs only by a constant orientation on that box: deform each factor to its sign through nonzero factors. Take a sufficiently small **real** target regular for the real system, using Sard's theorem. In every box with $U\ne V$ there are at least $|d_{UV}|$ real preimages. They are also nonsingular complex preimages since the complex Jacobian at a real point is the same matrix.

Meanwhile, any chosen finite collection of regular physical images persists as distinct complex roots at that target. Their original points are disjoint from the compact truncated off-diagonal boxes: a physical solution with real coordinates has $x=y$. Thus the continued roots also stay separate from those counted in the boxes.

Finally move the target slightly again, now to a regular value for the **complex** system viewed as a real map. All the simple roots just counted persist, whether or not the first target had other singular complex roots. There are exactly $C$ roots in the ball by degree, since all signs are positive. This proves the bound. In particular no simplicity assumption on the original ghost roots and no regularity of the full caustic are required.

To pass to nongeneric positions use p. 2 with the worst loss over generic arrangements. No claim is made that the individual box degrees stay fixed when the pole ordering data change.
