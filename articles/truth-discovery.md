---
title: Truth discovery
category: Databases
summary: Truth discovery (also known as truth finding ) is the process of choosing the actual true value for a data item when different data sources provide conflicting information on it.
tags: databases, truth, discovery
---

Truth discovery (also known as truth finding ) is the process of choosing the actual true value for a data item when different data sources provide conflicting information on it.
Several algorithms have been proposed to tackle this problem, ranging from simple methods like majority voting to more complex ones able to estimate the trustworthiness of data sources.
Truth discovery problems can be divided into two sub-classes: single-truth and multi-truth. In the first case only one true value is allowed for a data item (e.g birthday of a person, capital city of a country). While in the second case multiple true values are allowed (e.g. cast of a movie, authors of a book).
Typically, truth discovery is the last step of a data integration pipeline, when the schemas of different data sources have been unified and the records referring to the same data item have been detected.
## General principles
The abundance of data available on the web makes more and more probable to find that different sources provide (partially or completely) different values for the same data item. This, together with the fact that we are increasing our reliance on data to derive important decisions, motivates the need of developing good truth discovery algorithms.
Many currently available methods rely on a voting strategy to define the true value of a data item. Nevertheless, recent studies, have shown that, if we rely only on majority voting, we could get wrong results even in 30% of the data items.
## Single-truth vs multi-truth discovery
Single-truth and multi-truth discovery are two very different problems.
## Single-truth methods
Most of the currently available truth discovery methods have been designed to work well only in the single-truth case.
## Information-retrieval based
These methods estimate source trustworthiness using similarity measures typically used in information retrieval. Source trustworthiness is computed as the cosine similarity (or other similarity measures) between the set of values provided by the source and the set of values considered true (either selected in a probabilistic way or obtained from a ground truth).
## Bayesian based
These methods use Bayesian inference to define the probability of a value being true conditioned on the values provided by all the sources.
where is a value provided for a data item and is the set of the observed values provided by all the sources for that specific data item.
The trustworthiness of a source is then computed based on the accuracy of the values that provides. Other more complex methods exploit Bayesian inference to detect copying behaviors and use these insights to better assess source trustworthiness.
## Applications
Many real-world applications can benefit from the use of truth discovery algorithms. Typical domains of application include: healthcare, crowd/social sensing, crowdsourcing aggregation, information extraction and knowledge base construction.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Truth_discovery&oldid=1386018307
