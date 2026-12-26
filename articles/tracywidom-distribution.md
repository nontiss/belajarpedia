---
title: Tracy–Widom distribution
category: Continuous distributions
summary: The Tracy–Widom distribution is a probability distribution from random matrix theory introduced by . It is the distribution of the normalized largest eigenvalue of a random Hermitian matrix.
tags: continuous distributions, random matrices, special functions, tracy, widom
---

The Tracy–Widom distribution is a probability distribution from random matrix theory introduced by . It is the distribution of the normalized largest eigenvalue of a random Hermitian matrix. The distribution is defined as a Fredholm determinant.
In practical terms, Tracy–Widom is the crossover function between the two phases of weakly versus strongly coupled components in a system.
It also appears in the distribution of the length of the longest increasing subsequence of random permutations, as large-scale statistics in the Kardar-Parisi-Zhang equation, in current fluctuations of the asymmetric simple exclusion process (ASEP) with step initial condition, and in simplified mathematical models of the behavior of the longest common subsequence problem on random inputs. See and for experimental testing (and verifying) that the interface fluctuations of a growing droplet (or substrate) are described by the TW distribution (or ) as predicted by .
The distribution is of particular interest in multivariate statistics. For a discussion of the universality of , , see . For an application of to inferring population structure from genetic data see .
In 2017 it was proved that the distribution F is not infinitely divisible.
## Definition as a law of large numbers
Let denote the cumulative distribution function of the Tracy–Widom distribution with given . It can be defined as a law of large numbers, similar to the central limit theorem.
There are typically three Tracy–Widom distributions, , with . They correspond to the three gaussian ensembles: orthogonal ( ), unitary ( ), and symplectic ( ). However, the Tracy–Widom distribution family allows arbitrary , though the cases other than are not known to be solvable by Painlevé transcendents.
In general, consider a gaussian ensemble with beta value , with its diagonal entries having variance 1, and off-diagonal entries having variance , and let be probability that an matrix sampled from the ensemble have maximal eigenvalue , then define where denotes the largest eigenvalue of the random matrix. The shift by centers the distribution, since at the limit, the eigenvalue distribution converges to the semicircular distribution with radius . The multiplication by is used because the standard deviation of the distribution scales as (first derived in ).
For example:
where the matrix is sampled from the gaussian unitary ensemble with off-diagonal variance .
The definition of the Tracy–Widom distributions may be extended to all (Slide 56 in , ).
One may naturally ask for the limit distribution of second-largest eigenvalues, third-largest eigenvalues, etc. They are known. the extreme eigenvalue distribution is modified.
## Functional forms
## Fredholm determinant
can be given as the Fredholm determinant
of the kernel ("Airy kernel") on square integrable functions on the half line , given in terms of Airy functions Ai by
## Painlevé transcendents
can also be given as an integral
in terms of a solution of a Painlevé equation of type II
with boundary condition This function is a Painlevé transcendent.
Other distributions are also expressible in terms of the same :
## Functional equations
Define then
Let be the length of the longest increasing subsequence in a random permutation sampled uniformly from , the permutation group on n elements. Then the cumulative distribution function of converges to .
## Third-order phase transition
The Tracy–Widom distribution exhibits a third-order phase transition in the large deviation behavior of the largest eigenvalue of a random matrix. This transition occurs at the edge of the Wigner semicircle distribution, where the probability density of the largest eigenvalue follows distinct scaling laws depending on whether it deviates to the left or right of the edge.
Let denote the rate function governing the large deviations of the largest eigenvalue . For a Gaussian unitary ensemble, the probability density function of satisfies, for large ,
where for deviations to the left of the spectral edge and for deviations to the right. When the small-deviation parts of the probability density are included, we have
The rate function is given by separate expressions for and .
Near the critical point , the leading order behavior is
The third derivative of is discontinuous at , which classifies this as a third-order phase transition. This type of transition is analogous to the Gross-Witten-Wadia phase transition in lattice gauge theory and the Douglas-Kazakov phase transition in two-dimensional quantum chromodynamics. The discontinuity in the third derivative of the free energy marks a fundamental change in the behavior of the system, where fluctuations transition between different scaling regimes.
This third-order transition has also been observed in problems related to the maximal height of non-intersecting Brownian excursions, conductance fluctuations in mesoscopic systems, and entanglement entropy in random pure states. and at the limit, where is the Riemann zeta function, and .
This allows derivation of behavior of . For example,
## Painlevé transcendent
The Painlevé transcendent has asymptotic expansion at (equation 4.1 of ) This is necessary for numerical computations, as the solution is unstable: any deviation from it tends to drop it to the branch instead.
## Numerics
Numerical techniques for obtaining numerical solutions to the Painlevé equations of the types II and V, and numerically evaluating eigenvalue distributions of random matrices in the beta-ensembles were first presented by using MATLAB. These approximation techniques were further analytically justified in and used to provide numerical evaluation of Painlevé II and Tracy–Widom distributions (for ) in S-PLUS. These distributions have been tabulated in to four significant digits for values of the argument in increments of 0.01; a statistical table for p-values was also given in this work. gave accurate and fast algorithms for the numerical evaluation of and the density functions
for . These algorithms can be used to compute numerically the mean, variance, skewness and excess kurtosis of the distributions .
Functions for working with the Tracy–Widom laws are also presented in the R package 'RMTstat' by and MATLAB package 'RMLab' by .
For a simple approximation based on a shifted gamma distribution see .
developed a spectral algorithm for the eigendecomposition of the integral operator , which can be used to rapidly evaluate Tracy–Widom distributions, or, more generally, the distributions of the th largest level at the soft edge scaling limit of Gaussian ensembles, to machine accuracy.
## Tracy-Widom and KPZ universality
The Tracy–Widom distribution appears as a limit distribution in the universality class of the KPZ equation. For example it appears under scaling of the one-dimensional KPZ equation with fixed time.
## Footnotes

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Tracy%E2%80%93Widom_distribution&oldid=1383463445
