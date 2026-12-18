# Two concrete lower bounds

List each pole with its positive mass in the convention of p. 1. All finite decimals are exact. In both examples $\epsilon_2=1/(d-1)$.

**Two planes.** Take $d=5.556206$. The pole-mass pairs are
$$
\begin{aligned}
 & (2.291806,41.673385),\quad (6.968766,0.236596),\\
 & (8.851130,2.940766)\qquad \text{on plane one},\\
 & (1,24.062188/(d-1)),\quad (3.133255,4.930619/(d-1))
                \quad \text{on plane two}.
\end{aligned}
$$
The certificate gives 12 axial images and 14 reflected pairs, thus at least 40.

**Three planes.** Take $h=59/25$, $d=h^2$, $b=41/5$, $t=10^{-10}$ and $\epsilon_3=t^2$. Use
$$
\begin{array}{c|cc}
 1&(h,33)&(b,21/5)\\
 2&(1,33/(d-1))&(b/h,21/(5(d-1)))\\
 3&(-t,t^2)&(t,t^2).
\end{array}
$$
The first block comes from [our reversal-fixed example](https://github.com/DelicateNorman/collinear-lens-path/blob/0005cad68b53dc98c9290078c060a5491476da43/mirror/cubic.md). With the third ray written $tw$, the last row after division by $t$ tends to $w-1/(\bar w-1)-1/(\bar w+1)$, with zeros $0,\pm\sqrt3,\pm i$. This suggests stacking 31 and 5 images as in [KLP](https://arxiv.org/abs/2302.11735) and [Vats, Block Composition](https://doi.org/10.5281/zenodo.24862418). The finite check gives 27 axial images and 64 pairs, at least 155.

**Distances.** Write $D_i$ for cumulative flat distances up to the source $D_{k+1}$. By [KLP, Appendix V.A](https://arxiv.org/abs/2302.11735), $\epsilon_i=\Delta_{i+1}/\Delta_i$ where $\Delta_i=1/D_{i-1}-1/D_i$ for $i\ge2$. Set $\Delta_2=1$, choose the later differences recursively and $D_{k+1}=1$, then solve backwards. All distances increase strictly and all plane factors can be absorbed in positive masses.
