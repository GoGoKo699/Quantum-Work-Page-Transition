# Learning path for work at the page transition

J. Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), author-hosted text, Chapter 7 on permutation invariance and unitarily invariant measures, especially the relation between Haar measure and uniform spherical measure.

Twelve background steps introduce work measurements and random sectors. The final eighteen identify the limiting law and explain the role of circuit size.

Each step builds on the preceding one unless it names a different starting point. The linked page gives the scientific argument behind each goal.

## Background

**M01 · What is a unit-gap spin?** Associate a count with its energy. [Source](../references/README.md#educational-source)

**M02 · Where is the control boundary?** Distinguish the accessible spins from the complement. [Source](../references/README.md#educational-source)

**M03 · What is work here?** Compare two measured local energies. [Source](../references/README.md#educational-source)

**M04 · Who chooses the drive?** Separate knowledge of the realization from measurement feedback. [Source](../references/README.md#educational-source)

**M05 · What is a fixed-excitation state?** Count the available global basis vectors. [Source](../references/README.md#educational-source)

**M06 · How is Haar randomness defined?** Relate a uniform direction to a normalized Gaussian vector. [Source](../references/README.md#educational-source)

**M07 · What survives tracing out the complement?** Use orthogonal complementary charges. [Source](../references/README.md#educational-source)

**M08 · What is Schmidt rank?** Identify the smaller dimension of a bipartite block. [Source](../references/README.md#educational-source)

**M09 · What does a Haar second moment determine?** Relate the symmetric projector to reduced purity. [Source](../references/README.md#educational-source)

**M10 · What does an energy cutoff count?** Sum the dimensions of allowed target levels. [Source](../references/README.md#educational-source)

**M11 · What varies near a half cut?** Compare the two subsystem sizes at square-root scale. [Source](../references/README.md#educational-source)

**M12 · Which probability is being optimized?** Distinguish conditional work randomness from drawing a typical state. [Source](../references/README.md#educational-source)

## The argument

**M13 · What is the typical mass of one block?** Obtain its mean from the ratio of dimensions. [Derivation](../science/sectors.md)

**M14 · Why are all block masses reliable?** Sum the Dirichlet deviations. [Derivation](../science/sectors.md)

**M15 · What controls the conditional spectrum?** Use the swap identity for purity. [Derivation](../science/sectors.md)

**M16 · How much slack is harmless?** Compare polynomial rank factors with square-root exponents. [Derivation](../science/sectors.md)

**M17 · Where does the normal variable enter?** Compute the hypergeometric variance. [Derivation](../science/sectors.md)

**M18 · How many vectors fit below a requested energy?** Evaluate the cumulative binomial volume. [Derivation](../science/assignment.md)

**M19 · How does purity obstruct compression?** Apply the operator inner-product inequality. [Derivation](../science/assignment.md)

**M20 · How can one drive serve many thresholds?** Sort all sector eigenvectors by the same rank key. [Derivation](../science/assignment.md)

**M21 · What is the price of sharing output space?** Bound the ranks occupied by earlier sectors. [Derivation](../science/assignment.md)

**M22 · Why is the energy derivative nonzero?** Identify the entropy slope below half filling. [Derivation](../science/assignment.md)

**M23 · Which dimension becomes scarce?** Compare complementary log sizes around the half cut. [Derivation](../science/assignment.md)

**M24 · Why clip the Gaussian?** Track the smaller rank through both parameter regimes. [Derivation](../science/assignment.md)

**M25 · What happens at zero work?** Separate an atom of a weak limit from a microscopic guarantee. [Derivation](../science/assignment.md)

**M26 · Why does averaging first matter?** Replace occupied directions by the full sector. [Derivation](../science/circuits.md)

**M27 · What limits atypical fixed drives?** Bound the quadratic score on the Haar sphere. [Derivation](../science/circuits.md)

**M28 · How can all short circuits be covered?** Count locations and discretize local gates. [Derivation](../science/circuits.md)

**M29 · Why can controls depend on the sample?** Compare net size with concentration strength. [Derivation](../science/circuits.md)

**M30 · What makes the effect operationally costly?** Reconcile the common optimal assignment with the short-circuit obstruction. [Derivation](../science/circuits.md)

## From the source to the result

The text explains that a Haar unitary applied to a fixed vector produces a uniform direction. Restrict that direction to a fixed excitation subspace. A measured charge k divides the state into a rectangular matrix, and its rank is bounded by its shorter side. This gives two different dimensions to compare with the low-energy volume. For one known realization the rank controls the answer. Averaging first fills the entire local charge sector and destroys the available compression.

[Overview](../README.md) · [Scientific account](../science/README.md) · [Finite calculation](../verification/README.md)
