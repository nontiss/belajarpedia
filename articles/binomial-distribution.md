---
title: Binomial distribution
category: Discrete distributions
summary: In probability theory and statistics, the binomial distribution with parameters and is the discrete probability distribution of the number of successes in a sequence of independent experiments, each asking a yes–no question, and each with i
tags: discrete distributions, factorial and binomial topics, conjugate prior distributions, binomial, distribution
---

In probability theory and statistics, the binomial distribution with parameters and is the discrete probability distribution of the number of successes in a sequence of independent experiments, each asking a yes–no question, and each with its own Boolean-valued outcome: success (with probability ) or failure (with probability ). A single success/failure experiment is also called a Bernoulli trial or Bernoulli experiment, and a sequence of outcomes is called a Bernoulli process. For a single trial, that is, when , the binomial distribution is a Bernoulli distribution. The binomial distribution is the basis for the binomial test of statistical significance.
The binomial distribution is frequently used to model the number of successes in a sample of size drawn with replacement from a population of size . If the sampling is carried out without replacement, the draws are not independent and so the resulting distribution is a hypergeometric distribution, not a binomial one. However, for much larger than , the binomial distribution remains a good approximation, and is widely used.
## Definitions
## Probability mass function
If the random variable follows the binomial distribution with parameters (a natural number) and , we write . The probability of getting exactly successes in independent Bernoulli trials (with the same rate ) is given by the probability mass function:
for , where
is the binomial coefficient. The formula can be understood as follows: is the probability of obtaining the sequence of independent Bernoulli trials in which trials are "successes" and the remaining trials are "failures". Since the trials are independent with probabilities remaining constant between them, any sequence of trials with successes (and failures) has the same probability of being achieved (regardless of positions of successes within the sequence). There are such sequences, since the binomial coefficient counts the number of ways to choose the positions of the successes among the trials. The binomial distribution is concerned with the probability of obtaining of these sequences, meaning the probability of obtaining one of them ( ) must be added times, hence .
In creating reference tables for binomial distribution probability, usually, the table is filled in up to values. This is because for , the probability can be calculated by its complement as
## Example
Suppose a biased coin comes up heads with probability 0.3 when tossed. The probability of seeing exactly 4 heads in 6 tosses is
## Cumulative distribution function
The cumulative distribution function can be expressed as:
for any integer .
It can also be represented in terms of the regularized incomplete beta function, as follows:
which is equivalent to the cumulative distribution functions of the beta distribution and of the -distribution:
Some closed-form bounds for the cumulative distribution function are given .
## Properties
## Expected value and variance
If , that is, is a binomially distributed random variable, being the total number of experiments and the probability of each experiment yielding a successful result, then the expected value of is:
This follows from the linearity of the expected value along with the fact that is the sum of identical Bernoulli random variables, each with expected value . In other words, if are identical (and independent) Bernoulli random variables with parameter , then and
The variance is:
This similarly follows from the fact that the variance of a sum of independent random variables is the sum of the variances.
## Higher moments
The first 6 central moments, defined as , are given by
The non-central moments satisfy
and in general
where are the Stirling numbers of the second kind, and is the -th falling power of .
A simple bound
follows by bounding the Binomial moments via the higher Poisson moments:
This shows that if , then is at most a constant factor away from .
The moment-generating function is .
## Mode
Usually the mode of a binomial distribution is equal to , where is the floor function. However, when is an integer and is neither 0 nor 1, then the distribution has two modes: and . When is equal to 0 or 1, the mode will be 0 and correspondingly. These cases can be summarized as follows:
Proof: Let
For only has a nonzero value with . For we find and for . This proves that the mode is 0 for and for .
Let . We find
From this follows
So when is an integer, then and is a mode. In the case that , then only is a mode.
## Median
In general, there is no single formula to find the median for a binomial distribution, and it may even be non-unique. However, several special results have been established:
- If is an integer, then the mean, median, and mode coincide and equal .
- Any median must lie within the interval .
- A median cannot lie too far away from the mean: .
- The median is unique and equal to when (except for the case when and is odd).
- When and is odd, any number in the interval is a median of the binomial distribution. If and is even, then is the unique median.
## Tail bounds
For , upper bounds can be derived for the lower tail of the cumulative distribution function , the probability that there are at most successes. Since , these bounds can also be seen as bounds for the upper tail of the cumulative distribution function for .
Hoeffding's inequality yields the simple bound
which is however not very tight. In particular, for , we have that (for fixed , with ), but Hoeffding's bound evaluates to a positive constant.
A sharper bound can be obtained from the Chernoff bound:
where is the relative entropy (or Kullback-Leibler divergence) between an -coin and a -coin (that is, between the and distribution):
Asymptotically, this bound is reasonably tight; see
which implies the simpler but looser bound
For and for even , it is possible to make the denominator constant:
## Statistical inference
## Estimation of parameters
When is known, the parameter can be estimated using the proportion of successes:
This estimator is found using maximum likelihood estimator and also the method of moments. This estimator is unbiased and uniformly with minimum variance, proven using Lehmann–Scheffé theorem, since it is based on a minimal sufficient and complete statistic (that is, ). It is also consistent both in probability and in MSE. This statistic is asymptotically normal thanks to the central limit theorem, because it is the same as taking the mean over Bernoulli samples. It has a variance of , a property which is used in various ways, such as in Wald's confidence intervals.
A closed form Bayes estimator for also exists when using the Beta distribution as a conjugate prior distribution. When using a general as a prior, the posterior mean estimator is:
The Bayes estimator is asymptotically efficient and as the sample size approaches infinity ( ), it approaches the MLE solution. The Bayes estimator is biased (how much depends on the priors), admissible and consistent in probability. Using the Bayesian estimator with the Beta distribution can be used with Thompson sampling.
For the special case of using the standard uniform distribution as a non-informative prior, , the posterior mean estimator becomes:
(A posterior mode should just lead to the standard estimator.) This method is called the rule of succession, which was introduced in the 18th century by Pierre-Simon Laplace.
When relying on Jeffreys prior, the prior is , which leads to the estimator:
When estimating with very rare events and a small (for example, if ), then using the standard estimator leads to which sometimes is unrealistic and undesirable. In such cases there are various alternative estimators. One way is to use the Bayes estimator , leading to:
Another method is to use the upper bound of the confidence interval obtained using the rule of three:
## Confidence intervals for the parameter p
Even for quite large values of , the actual distribution of the mean is significantly nonnormal. Because of this problem several methods to estimate confidence intervals have been proposed.
In the equations for confidence intervals below, the variables have the following meaning:
- is the number of successes out of , the total number of trials
- is the proportion of successes
- is the quantile of a standard normal distribution (that is, probit) corresponding to the target error rate . For example, for a 95% confidence level the error , so and .
## Wald method
A continuity correction of may be added.
## Agresti–Coull method
Here the estimate of is modified to
This method works well for and . See here for . For use the Wilson (score) method below.
## Arcsine method
## Wilson (score) method
The notation in the formula below differs from the previous formulas in two respects:
- Firstly, has a slightly different interpretation in the formula below: it has its ordinary meaning of 'the th quantile of the standard normal distribution', rather than being a shorthand for 'the th quantile'.
- Secondly, this formula does not use a plus-minus to define the two bounds. Instead, one may use to get the lower bound, or use to get the upper bound. For example: for a 95% confidence level the error , so one gets the lower bound by using , and one gets the upper bound by using .
## Comparison
The so-called "exact" (Clopper–Pearson) method is the most conservative.
A Binomial distributed random variable can be considered as the sum of Bernoulli distributed random variables. So the sum of two Binomial distributed random variables and is equivalent to the sum of Bernoulli distributed random variables, which means . This can also be proven directly using the addition rule.
However, if and do not have the same probability , then the variance of the sum will be smaller than the variance of a binomial variable distributed as .
## Poisson binomial distribution
The binomial distribution is a special case of the Poisson binomial distribution, which is the distribution of a sum of independent non-identical Bernoulli trials .
## Ratio of two binomial distributions
This result was first derived by Katz and coauthors in 1978.
Let and be independent. Let .
Then is approximately normally distributed with mean and variance .
## Conditional binomials
If and (the conditional distribution of , given ), then is a simple binomial random variable with distribution .
For example, imagine throwing balls to a basket and taking the balls that hit and throwing them to another basket . If is the probability to hit then is the number of balls that hit . If is the probability to hit then the number of balls that hit is and therefore .
Since and , by the law of total probability,
Since the equation above can be expressed as
Factoring and pulling all the terms that don't depend on out of the sum now yields
After substituting in the expression above, we get
Notice that the sum (in the parentheses) above equals by the binomial theorem. Substituting this in finally yields
and thus as desired.
## Bernoulli distribution
The Bernoulli distribution is a special case of the binomial distribution, where . Symbolically, has the same meaning as . Conversely, any binomial distribution, , is the distribution of the sum of independent Bernoulli trials, , each with the same probability .
## Normal approximation
If is large enough, then the skew of the distribution is not too great. In this case a reasonable approximation to is given by the normal distribution
and this basic approximation can be improved in a simple way by using a suitable continuity correction.
The basic approximation generally improves as increases (at least 20) and is better when is not near to 0 or 1. Various rules of thumb may be used to decide whether is large enough, and is far enough from the extremes of zero or one:
- One rule or equal to 5. However, the specific number varies from source to source, and depends on how good an approximation one wants. In particular, if one uses 9 instead of 5, the rule implies the results stated in the previous paragraphs.
Assume that both values and are greater than 9. Since , we easily have that
We only have to divide now by the respective factors and , to deduce the alternative form of the 3-standard-deviation rule:
The following is an example of applying a continuity correction. Suppose one wishes to calculate for a binomial random variable . If has a distribution given by the normal approximation, then is approximated by . The addition of 0.5 is the continuity correction; the uncorrected normal approximation gives considerably less accurate results.
This approximation, known as de Moivre–Laplace theorem, is a huge time-saver when undertaking calculations by hand (exact calculations with large are very onerous); historically, it was the first use of the normal distribution, introduced in Abraham de Moivre's book The Doctrine of Chances in 1738. Nowadays, it can be seen as a consequence of the central limit theorem since is a sum of independent, identically distributed Bernoulli variables with parameter . This fact is the basis of a hypothesis test, a "proportion z-test", for the value of using , the sample proportion and estimator of , in a common test statistic.
For example, suppose one randomly samples people out of a large population and ask them whether they agree with a certain statement. The proportion of people who agree will of course depend on the sample. If groups of people were sampled repeatedly and truly randomly, the proportions would follow an approximate normal distribution with mean equal to the true proportion of agreement in the population and with standard deviation
## Poisson approximation
The binomial distribution converges towards the Poisson distribution as the number of trials goes to infinity while the product converges to a finite limit. Therefore, the Poisson distribution with parameter can be used as an approximation to of the binomial distribution if is sufficiently large and is sufficiently small. According to rules of thumb, this approximation is good if and such that , or if and such that , or if and .
Concerning the accuracy of Poisson approximation, see Novak, ch. 4, and references therein.
## Limiting distributions
- Poisson limit theorem : As approaches and approaches 0 with the product held fixed, the distribution approaches the Poisson distribution with expected value .
Given a uniform prior, the posterior distribution for the probability of success given independent events with observed successes is a beta distribution.
## Computational methods
## Random number generation
Methods for random number generation where the marginal distribution is a binomial distribution are well-established.
One way to generate random variates samples from a binomial distribution is to use an inversion algorithm. To do so, one must calculate the probability that for all values from through . (These probabilities should sum to a value close to one, in order to encompass the entire sample space.) Then by using a pseudorandom number generator to generate samples uniformly between 0 and 1, one can transform the calculated samples into discrete numbers by using the probabilities calculated in the first step.
## History
This distribution was derived by Jacob Bernoulli. He considered the case where where is the probability of success and and are positive integers. Blaise Pascal had earlier considered the case where , tabulating the corresponding binomial coefficients in what is now recognized as Pascal's triangle.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/wiki/Binomial_distribution
