---
title: Truncated normal distribution
category: Continuous distributions
summary: In probability and statistics, the truncated normal distribution is the probability distribution derived from that of a normally distributed random variable by bounding the random variable from either below or above (or both).
tags: continuous distributions, normal distribution, truncated, normal, distribution
---

In probability and statistics, the truncated normal distribution is the probability distribution derived from that of a normally distributed random variable by bounding the random variable from either below or above (or both). The truncated normal distribution has wide applications in statistics and econometrics.
## Definitions
Suppose has a normal distribution with mean and variance and lies within the interval . Then conditional on has a truncated normal distribution.
Its probability density function, , for , is given by
and by otherwise.
Here,
is the probability density function of the standard normal distribution and is its cumulative distribution function
By definition, if , then , and similarly, if , then .
The above formulae show that when the scale parameter of the truncated normal distribution is allowed to assume negative values. The parameter is in this case imaginary, but the function is nevertheless real, positive, and normalizable. The scale parameter of the untruncated normal distribution must be positive because the distribution would not be normalizable otherwise. The doubly truncated normal distribution, on the other hand, can in principle have a negative scale parameter (which is different from the variance, see summary formulae), because no such integrability problems arise on a bounded domain. In this case the distribution cannot be interpreted as an untruncated normal conditional on , of course, but can still be interpreted as a maximum-entropy distribution with first and second moments as constraints, and has an additional peculiar feature: it presents two local maxima instead of one, located at and .
## Properties
The truncated normal is one of two possible maximum entropy probability distributions for a fixed mean and variance constrained to the interval [a,b], the other being the truncated U . Truncated normals with fixed support form an exponential family.
Nielsen reported closed-form formula for calculating the Kullback-Leibler divergence and the Bhattacharyya distance between two truncated normal distributions with the support of the first distribution nested into the support of the second distribution.
## Moments
If the random variable has been truncated only from below, some probability mass has been shifted to higher values, giving a first-order stochastically dominating distribution and hence increasing the mean to a value higher than the mean of the original normal distribution. Likewise, if the random variable has been truncated only from above, the truncated distribution has a mean less than
Regardless of whether the random variable is bounded above, below, or both, the truncation is a mean-preserving contraction combined with a mean-changing rigid shift, and hence the variance of the truncated distribution is less than the variance of the original normal distribution.
## Two sided truncation
Source:
Let and . Then:
and
Care must be taken in the numerical evaluation of these formulas, which can result in catastrophic cancellation when the interval does not include . There are better ways to rewrite them that avoid this issue.
## One sided truncation (of lower tail)
Sources:
In this case then
and
where
## One sided truncation (of upper tail)
In this case then
give a simpler expression for the variance of one sided truncations. Their formula is in terms of the chi-square CDF, which is implemented in standard software libraries. provide formulas for (generalized) confidence intervals around the truncated moments.
## A recursive formula
As for the non-truncated case, there is a recursive formula for the truncated moments.
In particular, for , we have
## Proof
By the change of variables , one obtains
Using integration by parts yields
which gives the equation to be proven.
## Multivariate
Computing the moments of a multivariate truncated normal is harder.
## Generating values from the truncated normal distribution
A random variate defined as
with the cumulative distribution function of the normal distribution to be sampled from (i.e. with correct mean and variance) and its inverse, a uniform random number on , follows the distribution truncated to the range . This is simply the inverse transform method for simulating random variables. Although one of the simplest, this method can either fail when sampling in the tail of the normal distribution, or be much too slow. Thus, in practice, one has to find alternative methods of simulation.
One such truncated normal generator (implemented in Matlab and
in R (programming language) as trandn.R ) is based on an acceptance rejection idea due to Marsaglia. Despite the slightly suboptimal acceptance rate of in comparison with , Marsaglia's method is typically faster, Exact or perfect simulation is only feasible in the case of truncation of the normal distribution to a polytope region. In more general cases, introduce a general methodology for sampling truncated densities within a Gibbs sampling framework. Their algorithm introduces one latent variable and, within a Gibbs sampling framework, it is more computationally efficient than the algorithm of .

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Truncated_normal_distribution&oldid=1344949593
