---
title: Cumulative distribution function
category: Functions related to probability distributions
summary: In probability theory and statistics, the cumulative distribution function ( CDF ) of a real-valued random variable , or just distribution function of , evaluated at , is the probability that will take a value less than or equal to .
tags: functions related to probability distributions, cumulative, distribution, function
---

In probability theory and statistics, the cumulative distribution function ( CDF ) of a real-valued random variable , or just distribution function of , evaluated at , is the probability that will take a value less than or equal to .
Every probability distribution defined on the real numbers, discrete or "mixed" as well as continuous, is uniquely identified by a right-continuous monotone increasing function (a càdlàg function) satisfying and . And conversely, any such function is the cumulative distribution function of such a probability distribution.
In the case of a scalar continuous distribution, it gives the area under the probability density function from negative infinity to . Cumulative distribution functions are also used to specify the distribution of multivariate random variables.
## Definition
The cumulative distribution function of a real-valued random variable is the function given by
where the right-hand side represents the probability that the random variable takes on a value less than or equal to .
The probability that lies in the semi-closed interval , where , is therefore using the Fundamental Theorem of Calculus; i.e. given ,
as long as the derivative exists.
The CDF of an absolutely continuous random variable can be expressed as the integral of its probability density function as follows:
Suppose is the number of dots for an idealized roll of a die. Then its cumulative distribution function is given by the adjacent drawing.
As mentioned above (at the end of section Properties), can be used to determine the expected value of which leads to
(area of the yellow-highlighted surface; this sum also corresponds to the specific formula for random variables with finitely many outcomes).
## Derived functions
## Complementary cumulative distribution function (tail distribution)
Sometimes, it is useful to study the opposite question and ask how often the random variable is above a particular level. This is called the ( ) or simply the or , and is defined as
This has applications in statistical hypothesis testing, for example, because the one-sided p-value is the probability of observing a test statistic at least as extreme as the one observed. Thus, provided that the test statistic, T , has a continuous distribution, the one-sided p-value is simply given by the ccdf: for an observed value of the test statistic
In survival analysis, is called the survival function and denoted , while the term reliability function is common in engineering.
- Properties
- For a non-negative continuous random variable having an expectation, Markov's inequality states that
- As , and in fact provided that is finite. Proof: Assuming has a density function , for any Then, on recognizing and rearranging terms, as claimed.
- For a random variable having an expectation, and for a non-negative random variable the second term is 0. If the random variable can only take non-negative integer values, this is equivalent to
## Folded cumulative distribution
While the plot of a cumulative distribution often has an S-like shape, an alternative illustration is the folded cumulative distribution or mountain plot , which folds the top half of the graph over, that is
where denotes the indicator function and the second summand is the survivor function, thus using two scales, one for the upslope and another for the downslope. This form of illustration emphasises the median, dispersion (specifically, the mean absolute deviation from the median ) and skewness of the distribution or of the empirical results.
## Inverse distribution function (quantile function)
If the CDF F is strictly increasing and continuous then is the unique real number such that . This defines the inverse distribution function or quantile function.
Some distributions do not have a unique inverse (for example if for all , causing to be constant). In this case, one may use the generalized inverse distribution function , which is defined as
- Example 1: The median is .
- Example 2: Put . Then we call the 95th percentile.
Some useful properties of the inverse cdf (which are also preserved in the definition of the generalized inverse distribution function) are:
- is nondecreasing
- if and only if
- If has a distribution then is distributed as . This is used in random number generation using the inverse transform sampling-method.
- If is a collection of independent -distributed random variables defined on the same sample space, then there exist random variables such that is distributed as and with probability 1 for all .
The inverse of the cdf can be used to translate results obtained for the uniform distribution to other distributions.
## Empirical distribution function
The empirical distribution function is an estimate of the cumulative distribution function that generated the points in the sample. It converges with probability 1 to that underlying distribution. A number of results exist to quantify the rate of convergence of the empirical distribution function to the underlying cumulative distribution function.
## Multivariate case
## Definition for two random variables
When dealing simultaneously with more than one random variable the joint cumulative distribution function can also be defined. For example, for a pair of random variables , the joint CDF is given by
given the joint probability mass function in tabular form, determine the joint cumulative distribution function.
Solution: using the given table of probabilities for each potential range of X and Y , the joint cumulative distribution function may be constructed in tabular form:
## Definition for more than two random variables
For random variables , the joint CDF is given by
Interpreting the random variables as a random vector yields a shorter notation:
## Properties
Every multivariate CDF is:
- Monotonically non-decreasing for each of its variables,
- Right-continuous in each of its variables,
- and for all .
Not every function satisfying the above four properties is a multivariate CDF, unlike in the single dimension case. For example, let for or or and let otherwise. It is easy to see that the above conditions are met, and yet is not a CDF since if it was, then as explained below.
The probability that a point belongs to a hyperrectangle is analogous to the 1-dimensional case:
## Complex case
## Complex random variable
The generalization of the cumulative distribution function from real to complex random variables is not obvious because expressions of the form make no sense. However expressions of the form make sense. Therefore, we define the cumulative distribution of a complex random variables via the joint distribution of their real and imaginary parts:
## Complex random vector
Generalization of yields
as definition for the CDS of a complex random vector .
## Use in statistical analysis
The concept of the cumulative distribution function makes an explicit appearance in statistical analysis in two (similar) ways. Cumulative frequency analysis is the analysis of the frequency of occurrence of values of a phenomenon less than a reference value. The empirical distribution function is a formal direct estimate of the cumulative distribution function for which simple statistical properties can be derived and which can form the basis of various statistical hypothesis tests. Such tests can assess whether there is evidence against a sample of data having arisen from a given distribution, or evidence against two samples of data having arisen from the same (unknown) population distribution.
## Kolmogorov–Smirnov and Kuiper's tests
The Kolmogorov–Smirnov test is based on cumulative distribution functions and can be used to test to see whether two empirical distributions are different or whether an empirical distribution is different from an ideal distribution. The closely related Kuiper's test is useful if the domain of the distribution is cyclic as in day of the week. For instance Kuiper's test might be used to see if the number of tornadoes varies during the year or if sales of a product vary by day of the week or day of the month.
## References and Notes

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/wiki/Cumulative_distribution_function
