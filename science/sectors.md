# Work probabilities in a single realization

[Overview](../README.md) · [Science guide](README.md) · [Next](assignment.md)

There are $`K=\lfloor pn\rfloor`$ excitations and the controllable subsystem A has $`m=n/2+\gamma\sqrt n+o(\sqrt n)`$ spins, with γ fixed. Draw a pure vector ψ uniformly from the total-K subspace. Let U be a unitary on A, freely chosen as a function of ψ before either measurement. Measure the initial count k on A, apply U and measure the final count j. Both Hamiltonians count excitations. Work is $`W=k-j`$ in gap units, which scores energy transferred out by cyclic control. There is no conditioning of U on k and no claim about a physical battery.

Set $`h=-p\ln p-(1-p)\ln(1-p)`$, $`\beta=\ln((1-p)/p)`$ and $`v=p(1-p)`$. With Z standard normal put


```math
Y=\max\{0,2\gamma h/\beta+\sqrt v\, Z\}.
```


For every fixed $`w>0`$,


```math
\sup_U\Pr_\psi\{W\ge w\sqrt n\}
\ \longrightarrow\ \Pr\{Y\ge w\}
```


in probability over ψ. The [common rank assignment](assignment.md) simultaneously works for all positive thresholds, and its conditional work distribution scaled by $`\sqrt n`$ converges weakly in probability to the law of Y. At zero the limit has an atom. The formula does not specify the probability of strictly positive microscopic work.

## Two ways to count the space

The k sector is a tensor product of dimensions


```math
a_k=\binom m k,\quad b_k=\binom{n-m}{K-k},
\qquad r_k=\min(a_k,b_k).
```


Discard sectors with zero dimension. The measured probability $`P_k`$ has mean $`\pi_k=a_k b_k/\binom nK`$. For example, this follows by generating ψ from independent complex Gaussians and normalizing. Their squared norms in the sectors are independent gamma variables of shapes $`a_k b_k`$. Conditional normalized directions are Haar and independent of these norms. The resulting Dirichlet variances are $`\pi_k(1-\pi_k)/(\binom nK+1)`$, so the expected sum of absolute deviations is exponentially small by Cauchy–Schwarz.

The reduced state is already diagonal across different k because the complementary charges are orthogonal. Its conditional density matrix $`\rho_k`$ has rank at most $`r_k`$. The standard second Haar moment gives


```math
\mathbb E\,{\rm Tr}\rho_k^2
=\frac{a_k+b_k}{a_k b_k+1}\le2/r_k .
```


Indeed the average of two copies of a random pure projector is the normalized symmetric projector. Tracing against the swap of the A factors yields this formula. Markov's inequality and a union bound give $`{\rm Tr}\rho_k^2\le n^3/r_k`$ simultaneously with probability tending to one. The polynomial slack is negligible here.

The hypergeometric law $`\pi_k`$ has mean $`mK/n`$ and variance $`m(K/n)(1-K/n)(n-m)/(n-1)`$. Hence


```math
Z_k=\frac{2(k-mp)}{\sqrt{nv}}
```


has a standard normal limit. This follows also by Stirling expansion of the two binomials on bounded standardized intervals and the variance bound outside them. The same limit holds for the typical measured law $`P_k`$.

[Sources and comparisons](../references/README.md)
