---
title: Two-way analysis of variance
category: Analysis of variance
summary: In statistics, the two-way analysis of variance ( ANOVA ) is used to study how two categorical independent variables affect one continuous dependent variable.
tags: analysis of variance, analysis, variance
---

In statistics, the two-way analysis of variance ( ANOVA ) is used to study how two categorical independent variables affect one continuous dependent variable. In 1925, Ronald Fisher mentioned the two-way ANOVA in his book, Statistical Methods for Research Workers (chapters 7 and 8). Through his work, Fisher showed that variation in experimental results could be traced to multiple causes. This made the method more practical for real world experiments. Later research refined the theory of two-way ANOVA, including a Yasunori Fujikoshi's 1993 review which focused on models with unbalanced data.
With the rise of statistical computing in the late twentieth century, two-way ANOVA became widely available in software such as SAS (software), SPSS, and R (software). In 2005, Andrew Gelman proposed a new interpretation of ANOVA, as a multilevel model, framing it as a way to describe hierarchical sources of variation rather than a single hypothesis test. This view remains influential in modern statistics.
The development of the two-way ANOVA provided the foundation for analyzing factorial data. The next section describes how data are arranged for this type of analysis.
## Data set
Consider a data set in which a dependent variable may be influenced by two factors which are potential sources of variation. The first factor has levels and the second has levels . Each combination defines a treatment, for a total of treatments. The number of replicates for treatment is denoted by , and let be the index of the replicate in this treatment . Let us hence denote by the random variable which observed value is the -th measure for treatment . The two-way ANOVA models all these variables as varying independently and normally around a mean, , with a constant variance, (homoscedasticity):
- Relevance of the data: The data must represent the question under investigation. For example, in the fertilizer-irrigation study the measurements of plant growth should directly reflect the treatments being compared, not unrelated variation like soil differences or measurement errors.
- Additivity and linearity: The mean of the response variable is influenced additively and linearly by the factors, unless an interaction term is included. This means that the effects of each factor combine in a way to predict the outcome, and the deviations from additivity are represented by the interaction term.
- Independence of errors: the errors (or residuals) must be independent across observations. In the fertilizer-irrigation example, the growth of one plant should not influence the growth measurement of another. Otherwise, the assumption of independence is violated.
- Homogeneity of variance: The variance of the dependent variable should be approximately equal across all treatment combinations (Homoscedasticity).
When the interaction term is not significant, it is appropriate to examine the two main effects separately. In unbalanced designs, results can vary slightly depending on the method used to calculate sums of squares. The three most common types are Type I (sequential), Type II (hierarchical), and Type III (marginal). Most statistical software programs use Type III sums of squares because they adjust each test for all other factors in the model, making the results easier to interpret in practice.
## Unbalanced designs
While two-way ANOVA works best with equal sample sizes, real-life experiments often have unequal group sizes, resulting in an unbalanced design. When the number of observations differs across treatment combinations, the two-way ANOVA no longer has orthogonality, meaning that the variation explained by one factor is no longer entirely independent of the other.
## Example
The following hypothetical dataset provides a simple example of how two-way ANOVA separates total variation into components explained by two experimental factors: Fertilizer type and Environmental condition. The measurements represent plant yields collected under different combinations of fertilizer and environmental settings.
From these results, the total variation (SS Total ) is divided into sums of squares for each main factor, their interaction, and random error. The ANOVA summary table below shows how much variation is attributed to each source.
Finally, the F-values for each effect are calculated by dividing the mean square of the factor by the mean square of the error:
If the interaction term is significant, it indicates that fertilizer type and environment influence yield in combination, and the next step would be to compare simple effects within each level. If the interaction is not significant, the two main effects can be interpreted separately. This kind of interpretation is standard in biometry and experimental design.
## Notes and Literature Cited

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Two-way_analysis_of_variance&oldid=1378199471
