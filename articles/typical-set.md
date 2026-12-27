---
title: Typical set
category: Information theory
summary: In information theory, the typical set is a set of sequences whose probability is approximately , where is the entropy of the source and is the sequence length.
tags: information theory, probability theory, typical
---

In information theory, the typical set is a set of sequences whose probability is approximately , where is the entropy of the source and is the sequence length. That this set has total probability close to one is a consequence of the asymptotic equipartition property (AEP) which is a kind of law of large numbers. The notion of typicality is only concerned with the probability of a sequence and not the actual sequence itself.
This is of great importance in information theory and source coding as it provides a theoretical means for compressing data, allowing us to represent almost all sequences using bits on average, and, hence, justifying the use of entropy as a measure of information from a source.
The AEP can also be proven for a large class of stationary ergodic processes, allowing typical set to be defined in more general cases.
Additionally, the typical set concept is foundational in understanding the limits of data transmission and error correction in communication systems. By leveraging the properties of typical sequences, efficient coding schemes like Shannon's source coding theorem and channel coding theorem are developed, enabling near-optimal data compression and reliable transmission over noisy channels.
## (Weakly) typical sequences (weak typicality, entropy typicality)
If a sequence x 1 , ..., x n is drawn from an independent identically-distributed random variable (IID) X defined over a finite alphabet , then the typical set, A ε ( n ) ( n ) is defined as those sequences which satisfy:
where
is the information entropy of X . The probability above need only be within a factor of 2 n ε . Taking the logarithm on all sides and dividing by -n , this definition can be equivalently stated as
For i.i.d sequence, since
we further have
By the law of large numbers, for sufficiently large n
## Properties
An essential characteristic of the typical set is that, if one draws a large number n of independent random samples from the distribution X , the resulting sequence ( x 1 , x 2 , ..., x n ) is very likely to be a member of the typical set, even though the typical set comprises only a small fraction of all the possible sequences. Formally, given any , one can choose n such that:
- The probability of a sequence from X (n) being drawn from A ε ( n ) is greater than 1 − ε , i.e.
- If the distribution over is not uniform, then the fraction of sequences that are typical is
- as n becomes very large, since where is the cardinality of .
For a general stochastic process with AEP, the (weakly) typical set can be defined similarly with replaced by (i.e. the probability of the sample limited to the time interval ), being the degree of freedom of the process in the time interval and being the entropy rate. If the process is continuous valued, differential entropy is used instead.
## Example
Counter-intuitively, the most likely sequence is often not a member of the typical set. For example, suppose that X is an i.i.d Bernoulli random variable with p (0)=0.1 and p (1)=0.9. In n independent trials, since p (1)> p (0), the most likely sequence of outcome is the sequence of all 1's, (1,1,...,1). Here the entropy of X is H ( X )=0.469, while
So this sequence is not in the typical set because its average logarithmic probability cannot come arbitrarily close to the entropy of the random variable X no matter how large we take the value of n .
For Bernoulli random variables, the typical set consists of sequences with average numbers of 0s and 1s in n independent trials. This is easily demonstrated: If p(1) = p and p(0) = 1-p , then for n trials with m 1's, we have
The average number of 1's in a sequence of Bernoulli trials is m = np . Thus, we have
For this example, if n =10, then the typical set consist of all sequences that have a single 0 in the entire sequence. In case p (0)= p (1)=0.5, then every possible binary sequences belong to the typical set.
## Strongly typical sequences (strong typicality, letter typicality)
If a sequence x 1 , ..., x n is drawn from some specified joint distribution defined over a finite or an infinite alphabet , then the strongly typical set, A ε,strong ( n ) is defined as the set of sequences which satisfy
where is the number of occurrences of a specific symbol in the sequence.
It can be shown that strongly typical sequences are also weakly typical (with a different constant ε), and hence the name. The two forms, however, are not equivalent. Strong typicality is often easier to work with in proving theorems for memoryless channels. However, as is apparent from the definition, this form of typicality is only defined for random variables having finite support.
## Jointly typical sequences
Two sequences and are jointly ε-typical if the pair is ε-typical with respect to the joint distribution and both and are ε-typical with respect to their marginal distributions and . The set of all such pairs of sequences is denoted by . Jointly ε-typical n -tuple sequences are defined similarly.
Let and be two independent sequences of random variables with the same marginal distributions and . Then for any ε>0, for sufficiently large n , jointly typical sequences satisfy the following properties:
## Applications of typicality
## Typical set encoding
In information theory, typical set encoding encodes only the sequences in the typical set of a stochastic source with fixed length block codes. Since the size of the typical set is about 2 nH(X) , only nH(X) bits are required for the coding, while at the same time ensuring that the chances of encoding error is limited to ε. Asymptotically, it is, by the AEP, lossless and achieves the minimum rate equal to the entropy rate of the source.
## Typical set decoding
In information theory, typical set decoding is used in conjunction with random coding to estimate the transmitted message as the one with a codeword that is jointly ε-typical with the observation. i.e.
where are the message estimate, codeword of message and the observation respectively. is defined with respect to the joint distribution where is the transition probability that characterizes the channel statistics, and is some input distribution used to generate the codewords in the random codebook.
## Universal null-hypothesis testing
See universal hypothesis testing.
## Universal channel code

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Typical_set&oldid=1378248857
