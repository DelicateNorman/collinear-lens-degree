# Checking the finite minimizations

The following pseudocode needs only small integer comparisons and signed counts. The actual frequencies, including nonminimal losses, are in **check_output.txt**.

~~~text
for each record:
    table := zero
    for each admissible ordered pair S,T:
        for X in vertices(S,T):
            for Y in vertices(T,S):
                a := intervals of X with pins shifted by signs at Y
                b := intervals of Y with pins shifted by signs at X
                table[a,b] += (-1)^(number of free entries in X)
    loss := sum over a != b of abs(table[a,b])
    record frequency of loss
~~~

For p. 7 the code checks the 280 words twice. The second pass independently generates an order dictionary from integer poles. Distinct codes and the upper count 280 verify coverage. It solves each zero-scale linear system over fractions, using the sign of the determinant of its real rows, with pinned equations replaced by coordinate rows. These determinants have the required signs by p. 4.

For pp. 8–9 there are two implementations.

* **cell3.py** uses the table and reversal. It handles each pair and its transpose together, sorting the two interval numbers. Equal boxes require care: different vertices giving the same box on both sides still contribute twice, while literally identical vertices contribute just once.
* **symbolic.py** builds vertices by matrix inversion with the middle row proportional to $(-u,1+u+v,-v)$, where $u=f/(1-f-g)$ and $v=g/(1-f-g)$ are positive. For each sign or interval comparison it divides the resulting linear form by a candidate predicate from p. 8. It checks that the quotient is independent of the poles and its numerator and denominator each have coefficients all of one strict sign. Hence the comparison holds throughout the positive quadrant with the recorded sign. It generates the records again, starting with permutations and placing the marks among **all** ordered poles and zero before removing unused comparisons. It tests each cut of $D_{ae}$ by comparing against the two middle poles individually.

The second route loops over all 213 ordered pairs. It checks the bijection of the two record lists and equality of the full degree tables for each record, accounting for transposition and the opposite digit convention. The signed sum is always $64-112+36-1=-13$.
