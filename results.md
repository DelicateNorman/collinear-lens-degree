# Real degree bounds for collinear lenses

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 18 December 2026 / Partial results

How many regular images can a collinear point-mass lens produce? [Henry Chan Jung, §5, question 3](https://doi.org/10.5281/zenodo.25340120) asks for sharp ceilings below the complex transfer count for two particular profiles. We prove strict improvements in both cases, with certified examples for lower bounds:
$$
 \boxed{40\le N_{\rm col}(3,2)\le52,\qquad
        155\le N_{\rm col}(2,2,2)\le189.}
$$
We do **not** know the sharp values. For the particular two-plane example we also check completeness. For the three-plane example we certify at least 155 images.

## Model

We use the three-term convention of [Keeton, Lundberg and Perry (KLP), Eq. (1.2)](https://arxiv.org/abs/2302.11735). Translate the real source to zero, use the common line as real axis, and absorb positive plane factors into the masses. For $k$ planes with $g_i$ distinct poles on plane $i$, set
$$
 P_i(u)=\sum_{\nu=1}^{g_i}\frac{m_{i\nu}}{u-a_{i\nu}},
 \quad a_{i\nu}\in\mathbb R,\quad m_{i\nu}>0.
$$
Starting with $z_1\in\mathbb C$ and $\epsilon_1=0$, iterate
$$
 z_{i+1}=(1+\epsilon_i)z_i-\epsilon_i z_{i-1}-P_i(\bar z_i),
 \quad i=1,\ldots,k,\qquad \epsilon_i>0\quad(i>1)
$$
with the $z_0$ term omitted. Count distinct initial points with $z_{k+1}=0$, avoiding poles and with invertible real derivative of $z_1\mapsto z_{k+1}$. Maximize over the stated data. Images need not lie on the axis. The positive coefficients in this model can be realized with flat distance ratios (p. 11).

Our upper bounds use a signed count separately in each pair of real boxes in a doubled system. A pair of *different* boxes can force solutions consuming part of the complex count without contributing a physical image. This extends the use of real ghosts in Jung's two-by-two result.
