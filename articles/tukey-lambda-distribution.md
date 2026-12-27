---
title: Tukey lambda distribution
category: Continuous distributions
summary: Formalized by John Tukey, the Tukey lambda distribution is a continuous, symmetric probability distribution defined in terms of its quantile function.
tags: continuous distributions, probability distributions with non-finite variance, tukey, lambda, distribution
---

Formalized by John Tukey, the Tukey lambda distribution is a continuous, symmetric probability distribution defined in terms of its quantile function. It is typically used to identify an appropriate distribution (see the comments below) and not used in statistical models directly.
The Tukey lambda distribution has a single shape parameter, , and as with other probability distributions, it can be transformed with a location parameter, , and a scale parameter, . Since the general form of probability distribution can be expressed in terms of the standard distribution, the subsequent formulas are given for the standard form of the function.
## Quantile function
For the standard form of the Tukey lambda distribution, the quantile function, (i.e. the inverse function to the cumulative distribution function) and the quantile density function, are
For most values of the shape parameter, , the probability density function (PDF) and cumulative distribution function (CDF) must be computed numerically. The Tukey lambda distribution has a simple, closed form for the CDF and / or PDF only for a few exceptional values of the shape parameter, for example: 2, 1, , 0 (see uniform distribution and and the logistic distribution
However, for any value of both the CDF and PDF can be tabulated for any number of cumulative probabilities, , using the quantile function to calculate the value , for each cumulative probability , with the probability density given by , the reciprocal of the quantile density function. As is the usual case with statistical distributions, the Tukey lambda distribution can readily be used by looking up values in a prepared table.
## Moments
The Tukey lambda distribution is symmetric around zero, therefore the expected value of this distribution, if it exists, is equal to zero. The variance exists for and except when is given by the formula
More generally, the -th order moment is finite when and is expressed (except when in terms of the beta function
Due to symmetry of the density function, all moments of odd orders, if they exist, are equal to zero.
## L-moments
Differently from the central moments, L-moments can be expressed in a closed form. For the th L-moment, is given by
The first six L-moments can be presented as follows:
## Generalization
The generalized lambda distribution (GLD) generalizes the lambda distribution by splitting the occurrences of λ in the quantile into two shape parameters (accounts for asymmetry), a scale parameter, and adds a location parameter. It is defined by the quantile function
The inverse function is the cumulative distribution function.
This distribution also has (rather complex) expressions for μ, σ, and the moments. A more commonly used form is FMKL (1988) which is valid as long as λ2 > 0;. There is also a variant of FMKL that adds skewness. The other alternative parameterization is GPD of van Staden and Loots (2009), which has simpler expressions for L-moments, a simple rule for parameter validity, and a skew parameter δ .
The GLD was developed by Ramberg and Schmeiser in 1974 for generating random numbers for Monte Carlo simulation. Other researchers found it useful for fitting various measurements in the natural sciences, finance, and economy. Its use spread to the field of statistical quality control and procedures are available for using it in the calculation of process capability indices.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Tukey_lambda_distribution&oldid=1362769161
