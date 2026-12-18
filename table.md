# Three planes: at most 189

For one copy encode $S$ (free coordinates) and $T$ (rows set to zero) by bit masks with left, middle, right bits of values $1,2,4$. The entries below are the coordinates of the vertex and expressions giving the signs of its three matrix rows. The only zeros shown are rows in $T$. Include the left-right reflection of each starred row, interchanging $a,e$ and $f,g$. Write $r=f/(1-g),\ s=g/(1-f)$.

$$
\begin{array}{cc|c|c}
 S&T&(x,y,z)&\text{signs from}\\ \hline
 0&0&(a,c,e)&(a-c,c-D_{ae},e-c)\\
 1&1^*&(c,c,e)&(0,c-Q_e,e-c)\\
 1&2^*&((c-ge)/f,c,e)&(c-Q_e,0,e-c)\\
 2&1^*&(a,a,e)&(0,a-Q_e,e-a)\\
 2&2&(a,D_{ae},e)&(a-Q_e,0,e-P_a)\\
 6&6^*&(a,P_a,P_a)&(a,0,0)\\
 6&5^*&(a,a,a)&(0,a,0)\\
 6&3^*&(a,a,a/s)&(0,0,a)\\
 5&6^*&(c/r,c,c)&(c,0,0)\\
 5&5&(c,c,c)&(0,c,0)\\
 7&7&(0,0,0)&(0,0,0)
\end{array}
$$
This is direct substitution in (2). For example $(c-ge)/f>a$ iff $c>D_{ae}$, and $a/s>e$ iff $a>Q_e$. Thus p. 8 gives all free intervals. The only omitted equal-size cases are $(1,4),(4,1)$ with a zero minor.

For every mask pair take the Cartesian product of its vertices and the vertices for the transposed masks. A free coordinate gets the number of smaller poles on its plane. A pin gets the number of smaller poles plus one if the **other** vertex has positive row sign there. Accumulate $(-1)^{|S|}$ at the resulting ordered box pair, where $|S|$ counts bits. By number of free coordinates the product sizes sum to $64+112+36+1=213$.

The minimum off-diagonal loss is 24 (48 records). The next loss is 26. Hence $N_{\rm col}(2,2,2)\le213-24=189$ without claiming attainability.
