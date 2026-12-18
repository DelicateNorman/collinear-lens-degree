# Two planes: at most 52

Divide the second equation by $\epsilon_2$, so the rows of $B$ act as $(x-y,dy-x)$ with $d=1+1/\epsilon_2>1$. Let $A=(a_1,a_2,a_3)$ and $C_0=(c_1,c_2)$ be the sorted pole lists. Write $a,b$ for arbitrary choices on the first list and $c,e$ for choices on the second, allowing repeats between the two copies.

There are $1+25+36=62$ zero-scale roots, with the following complete counting rule:

* No pins gives the origin, sign $+$. Both copies pinned at both positions gives $(a,c),(b,e)$, sign $+$. Offset the first pair according to $b-e,de-b$ and the second according to $a-c,dc-a$.
* One pin on each copy gives sign $-$. For two first-plane pins use $(a,a/d),(b,b/d)$ with pin offsets of signs $b,a$ respectively. For two second-plane pins use $(c,c),(e,e)$ with offsets of signs $e,c$. For a first-plane pin followed by a second-plane pin use $(a,a),(dc,c)$ with offsets of signs $c,a$, and include the exchanged case.

These are exactly (2) and the side rule on p. 4. Thus we need only the order of $0$, the two $c$'s and their $d$ multiples, with the three $a$'s inserted. The five possible orders before insertion are represented at $d=2$ by
$$
        (10,15),\ (10,30),\ (-10,10),\ (-15,-10),\ (-30,-10).
$$
Indeed like signs give two orders on either side of zero and unlike signs one. Place the three ordered poles in the six gaps, allowing repeated gaps. This gives $5\binom83=280$ words.

Summing the absolute off-diagonal degrees gives minimum 10 on four words, with the next minimum 12. **atlas.py** implements this enumeration; **replay.py** independently solves (2) at $d=3$ and checks every entry. Therefore $N_{\rm col}(3,2)\le62-10=52$. Among strict orders, 52 would require, up to reflection,
$$
 0<c_1<a_1<\min(c_2,dc_1)\le\max(c_2,dc_1)<a_2<a_3<dc_2 .
$$
This condition is necessary only. For comparison the same algorithm on $(2,2)$ gives $33-2=31$, consistent with Jung.
