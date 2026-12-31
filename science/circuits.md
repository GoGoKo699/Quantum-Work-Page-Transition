# The price of knowing the state in usable coordinates

[Overview](../README.md) · [Science guide](README.md) · [Finite test](../verification/README.md)

Consider fixed $`w>0`$ and allow any sequence of one- and two-spin gates on A with arbitrary connectivity and no ancillas. If the gate count is at most $`G_n=\exp(o(n))`$, the best probability of $`W\ge w\sqrt n`$ tends to zero in probability over ψ, even for a sequence chosen after learning ψ.

## First fix a controller

The averaged global state is the normalized sector projector. Conditioned on k, A is now maximally mixed on its full charge space. The successful fraction for any fixed U is therefore at most


```math
\min\{1,V_m(\lfloor k-w\sqrt n\rfloor)/a_k\}.
```


On bounded standardized intervals this tends uniformly to zero by the [volume estimate](assignment.md). The omitted mass can be made arbitrarily small by hypergeometric concentration. Thus the mean score tends to zero uniformly over controllers fixed before sampling ψ.

## Then cover all short circuits

For fixed U the two-measurement success probability is $`\langle\psi|F_U|\psi\rangle`$ for a positive contraction, so it is 2-Lipschitz in the unit vector. Lévy concentration on the complex unit sphere of dimension $`D=\binom nK`$ bounds deviations above the mean by any fixed positive η by $`2\exp(-c D\eta^2)`$ for an absolute c and sufficiently large n. One can obtain this directly by diagonalizing the effect and writing the score as a ratio of exponential sums. For eigenvalues $`f_i\in[0,1]`$, the denominator is at least $`D/2`$ except with exponentially small probability. The centered numerator is $`\sum_i(f_i-\bar f)(X_i-1)`$ with independent mean-one exponentials. Its log moment generating function at $`|t|\le1/2`$ is at most $`2Dt^2`$ by expanding $`-\ln(1-u)-u`$. The Chernoff bound gives the required exponent.

Replacing U by a unitary within operator norm η changes the score by at most $`2\eta`$, by summing the measurement branches. A local gate net of mesh $`\eta/G_n`$ needs at most $`(C G_n/\eta)^{32}`$ elements by Euclidean volume in the real and imaginary entries of a four-dimensional unitary. Choose gate locations in at most $`n^2`$ ways and pad with identities. The total log net size is


```math
O\big(G_n\ln(nG_n/\eta)\big)=\exp(o(n)).
```


Products differ by at most η by telescoping. Since $`D=\exp(nh+o(n))`$, the union bound beats the net for every fixed η. Taking arbitrarily small fixed tolerances proves the result. No lower bound on the cost of preparing the random state is needed. The controller receives its description for free in both comparisons.

[Sources and comparisons](../references/README.md)
