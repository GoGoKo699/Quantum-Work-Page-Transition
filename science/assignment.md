# One unitary for all positive thresholds

[Overview](../README.md) · [Science guide](README.md) · [Next](circuits.md)

Take the [sector ranks](sectors.md) and write $`V_m(j)=\sum_{i=0}^j\binom mi`$ for the cumulative output volume, zero for negative j. A conditional charge k can beat threshold $`w\sqrt n`$ only by entering the space below or at $`j=\lfloor k-w\sqrt n\rfloor`$. For every U, Hilbert–Schmidt Cauchy–Schwarz bounds this conditional probability by


```math
\sqrt{V_m(j){\rm Tr}\rho_k^2}
\le \sqrt{n^3 V_m(j)/r_k}
```


on the typical event. A volume exponentially smaller than rank is useless.

For the reverse bound, list the occupied eigenvectors of the conditional states in order of increasing $`r_k`$, keeping each sector together. Map the list into the computational basis ordered by increasing energy. Extend this isometry to a unitary on A. Every occupied eigenvector of sector k then has output rank at most $`(m+1)r_k`$. Thus whenever the available volume exceeds this number, success conditional on k is certain. The assignment uses full classical information about the state. It is fixed independently of w.

## Crossing the rank threshold

Uniformly for bounded $`Z_k`$ and fixed real w, Stirling's formula gives


```math
\begin{aligned}
\ln a_k&=mh+\beta(k-mp)+O(\ln n),\\
\ln b_k&=(n-m)h-\beta(k-mp)+O(\ln n),\\
\ln V_m(j)&=\ln a_k-\beta w\sqrt n+O(\ln n).
\end{aligned}
```


The last line uses $`p\lt 1/2`$, so the final binomial dominates the cumulative volume up to a polynomial factor. Therefore


```math
\frac{\ln[V_m(j)/r_k]}{\sqrt n}
=\beta\left[\max\{0,2\gamma h/\beta+\sqrt v Z_k\}-w\right]+o(1).
```


Away from a fixed narrow margin around any positive threshold, the sign decides between the two bounds. The measured mass in that margin tends to the corresponding Gaussian mass, which vanishes as the margin shrinks. Tails outside a bounded standardized interval can be made arbitrarily small. This proves the optimal positive tails. The same volume estimate for each negative w gives success tending to one for the common assignment, proving the asserted weak convergence at every continuity point.

The crossover is a rank effect. A typical conditional sector has many fewer occupied directions than basis vectors just when the complement is too small. The released volume can pay for a lower energy. Entropy alone need not fix the probability of a particular payout.

[Sources and comparisons](../references/README.md)
