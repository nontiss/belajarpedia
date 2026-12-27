---
title: Two-proportion Z-test
category: Statistical tests
summary: The two-proportion Z-test (also called the two-sample proportion Z-test ) is a statistical hypothesis test for assessing whether two groups differ in the proportion of a binary outcome, in such a significant way that is beyond chance.
tags: statistical tests, normal distribution, experiments, proportion
---

The two-proportion Z-test (also called the two-sample proportion Z-test ) is a statistical hypothesis test for assessing whether two groups differ in the proportion of a binary outcome, in such a significant way that is beyond chance. For example, the proportion of patients responding positively to a treatment in a clinical trial versus control, the defect rate in quality control for two production lines, or the click-through rate in an A/B test of two alternative webpage designs.
The test is appropriate when each observation is independent from another, can be classified as a success or failure (i.e., a Bernoulli trial) and the sample sizes are large enough that the sampling distribution of each sample proportion is well approximated by the central limit theorem. Under those conditions the observed difference of sample proportions can be converted to a standardized z-statistic (using a pooled standard error) and compared to the standard normal distribution to obtain p-values or form confidence intervals for the difference in proportions (derived slightly differently). This also allows to determine required sample-size for a minimum-detectable-effect calculations.
The test is related to other well known tests such as Pearson's chi-squared test, Fisher's exact test for small samples, and McNemar's test for paired binary data.
## Definition
The two-proportion Z-test or two-sample proportion Z-test is a statistical method used to determine whether the difference between the proportions of two groups, coming from a binomial distribution is statistically significant. This approach relies on the observation that (for a sufficiently large samples) the sample proportions follow a normal distribution under the Central Limit Theorem, allowing the construction of a z-test for hypothesis testing (a Score test) and confidence interval estimation (a Wald test). It is used in various fields to compare success rates, response rates, or other proportions across different groups.
## Hypothesis test
The z-test for comparing two proportions is a frequentist statistical hypothesis test used to evaluate whether two independent samples have different population proportions for a binary outcome. Under mild regularity conditions (sufficiently large sample sizes and independent sampling), the sample proportions (which is the average of observations coming from a Bernoulli distribution) are approximately normally distributed under the central limit theorem, which permits using a z-statistic constructed from the difference of sample proportions and an estimated standard error.
The minimum detectable effect or MDE is the smallest difference between two proportions ( and ) that a statistical test can detect for a chosen type I error level ( ), statistical power ( ), and sample sizes ( and ). It is commonly used in study design to determine whether the sample sizes allows for a test with sufficient sensitivity to detect meaningful differences.
The MDE for when using the (two-sided) z-test formula for comparing two proportions, incorporating critical values for and , and the standard errors of the proportions: where is critical value for the significance level, is quantile for the desired power, and is when assuming the null is correct.
The MDE depends on the sample sizes, baseline proportions ( ), and test parameters. When the baseline proportions are not known, they need to be assumed or roughly estimated from a small study. Larger samples or smaller power requirements leads to a smaller MDE, making the test more sensitive to smaller differences. Researchers may use the MDE to assess the feasibility of detecting meaningful differences before conducting a study.
The Minimal Detectable Effect (MDE) is the smallest difference, denoted as , that satisfies two essential criteria in hypothesis testing:
- The null hypothesis ( ) is rejected at the specified significance level ( ).
- Statistical power ( ) is achieved under the alternative hypothesis ( ).
Given that the distribution is normal under the null and the alternative hypothesis, for the two criteria to happen, it is required that the distance of will be such that the critical value for rejecting the null ( ) is exactly in the location in which the probability of exceeding this value, under the null, is ( ), and also that the probability of exceeding this value, under the alternative, is .
The first criterion establishes the critical value required to reject the null hypothesis. The second criterion specifies how far the alternative distribution must be from to ensure that the probability of exceeding it under the alternative hypothesis is at least .
Condition 1: Rejecting
Under the null hypothesis, the test statistic is based on the pooled standard error ( ):
might be estimated (as described above).
To reject , the observed difference must exceed the critical threshold ( ) after properly inflating it to the SE:
If the MDE is defined solely as , the statistical power would be only 50% because the alternative distribution is symmetric about the threshold. To achieve a higher power level, an additional component is required in the MDE calculation.
Condition 2: Achieving power
Under the alternative hypothesis, the standard error is ( ).
It means that if the alternative distribution was centered around some value (e.g., ), then the minimal must be at least larger than to ensure that the probability of detecting the difference under the alternative hypothesis is at least .
Combining conditions
To meet both conditions, the total detectable difference incorporates components from both the null and alternative distributions. The MDE is defined as:
By summing the critical thresholds from the null and adding to it the relevant quantile from the alternative distributions, the MDE ensures the test satisfies the dual requirements of rejecting at significance level and achieving statistical power of at least .
## Assumptions and conditions
To ensure valid results, the following assumptions must be met:
- Independent random samples: The samples must be drawn independently from the populations of interest.
- Large sample sizes: Typically, should exceed 20. Fisher's exact test is more suitable for when the sample sizes are small.
Treatment of 2-by-2 contingency table has been investigated as early as the 19th century, with further work during the 20th century.
Notice that:
- When one or more cell counts are small (e.g. below 5 ), prefer exact tests (e.g., Fisher's exact test) or exact confidence intervals.
- For paired or matched binary data use McNemar's test rather than the two-sample z-test.
- The choice between pooled and unpooled variance matters: pooled variance is appropriate for hypothesis testing of equality ( ), whereas the unpooled variance is used for confidence intervals.
- Multiple testing, selection effects, and nonrandom sampling can invalidate p-values and CIs; these design issues should be addressed in the study methods.
In Bayesian inference context, proportions can be modeled using the Beta distribution. The parallel to two proportion z-test is performing similar inference using the difference of two Beta distributions.
## Newcombe's method
The standard asymptotic confidence interval (Wald interval) for the difference between proportions can suffer from poor coverage probabilities, particularly when the sample sizes are small or the proportions are close to 0 or 1. Additionally, the Wald method can sometimes produce "overshoot" limits that extend beyond the meaningful [−1, 1] range. To address this, Robert G. Newcombe proposed a highly robust alternative method based on the Wilson score interval.
Newcombe's method computes the confidence interval for the difference by first calculating these individual score intervals for each sample proportion independently. Let be the lower and upper bounds for , and be the lower and upper bounds for . The interval bounds for a given sample proportion with sample size are calculated as:
where is the critical value from the standard normal distribution (e.g., 1.96 for a 95% confidence level).
Once the individual bounds are calculated, the lower limit and upper limit for the difference between the two proportions are constructed as follows:
## Example
Suppose group 1 has 120 successes out of 1000 trials ( ) and group 2 has 150 successes out of 1000 trials ( ). The pooled proportion is . The pooled standard error is
The z-statistic is giving a two-sided p-value of about 0.0497 (just under 0.05). An approximate 95% confidence interval for the difference using the unpooled standard error is Because the 95% CI (just barely) excludes 0 and the p-value is ≈0.0497, the difference is statistically significant at the 5% level by the usual large-sample criteria (but is borderline; conclusions should account for study context and multiple testing if applicable).
## Software implementation
Implementations are available in many statistical environments. See below for implementation details in some popular languages. Other implementations also exists for SPSS, SAS, and Minitab.
## SQL
Direct implementation of the formulas from above, using Presto flavour of SQL (relying on VALUES, inverse_normal_cdf, and normal_cdf )

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Two-proportion_Z-test&oldid=1393145244
