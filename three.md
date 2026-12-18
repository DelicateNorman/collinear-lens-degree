# Three planes: order data

Use $x,y,z$ as coordinates **within one copy**. Replace its old third coordinate by $\epsilon_3 z/(1+\epsilon_3)$ and rescale rows positively. The matrix now acts as
$$
            (x-y,\ y-fx-gz,\ z-y),\quad
 f=\frac{\epsilon_2}{1+\epsilon_2},\qquad
 g=\frac{\epsilon_3}{(1+\epsilon_2)(1+\epsilon_3)}.
$$
We have $f,g>0$, $f+g<1$. Scale the third pole list accordingly. Denote the three resulting sorted pairs by $A,C_0,E$, with elements $a,c,e$ respectively. Auxiliary marks are
$$
  P_a=\frac{fa}{1-g},\qquad Q_e=\frac{ge}{1-f},\qquad
  D_{ae}=fa+ge.
$$
These marks are not deflection functions. We may exclude ties in the comparisons below by p. 2.

**Finite relaxation.** Enumerate the $7!/2^3=630$ orders of the six poles and zero respecting each list. For each:

1. Place each $P_a$ strictly between zero and $a$, recording its cut among the four marks $E,C_0$ (the number smaller). The two cuts must be nondecreasing in $a$. Independently do the same for $Q_e$ among $A,C_0$.
2. For each $a,e$ try cuts $0,1,2$ of $D_{ae}$ among $C_0$. Require monotonicity separately in $a,e$. Require each cut to be between the cuts of $P_a,e$ and also between those of $a,Q_e$, **inclusively**. Indeed
$$
 D_{ae}=(1-g)P_a+g e=f a+(1-f)Q_e.
$$

Every actual generic configuration produces one of the 40,330 records retained by this rule (**words3.py**). Some records might not be realizable. Taking a minimum over this superset is safe for the upper bound. The rule needs no assumption on relative scales of the plane distances. The next page gives the full prescription for computing a loss from one record.
