# Work at the Page transition

**At an equal cut of an isolated random spin state, a controller who knows the state can extract work of order the square root of the system size with nonvanishing probability.** One unitary attains all positive thresholds on this scale. Even with state knowledge, any subexponential number of two-spin gates gives vanishing probability at every fixed positive scaled threshold.

Take n unit-gap spins in a Haar-random pure state of fixed excitation density $`0\lt p\lt 1/2`$. The controller acts on just one side of the cut, with no bath, ancillas or feedback. Work is the measured decrease of that side's energy.

At an equal cut the optimal limiting probability of extracting at least $`w\sqrt n`$ for fixed $`w>0`$ is


```math
1-\Phi\left(\frac{w}{\sqrt{p(1-p)}}\right),
```


where Φ is the standard normal distribution function. Moving the cut by order $`\sqrt n`$ spins shifts this Gaussian before its negative part is clipped. The result concerns work from a known realization. Averaging the input state first removes the effect.

## Where to start

1. [Work probabilities in a single realization](science/sectors.md)
2. [One unitary for all positive thresholds](science/assignment.md)
3. [The price of knowing the state in usable coordinates](science/circuits.md)

[Scientific account](science/README.md) · [30 milestones and source bridge](learning/README.md) · [Related work and bibliography](references/README.md)

Run `python3 verification/check.py` at the repository root. The [verification guide](verification/README.md) describes the finite calculation and its limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
