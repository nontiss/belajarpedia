---
title: Sheffer stroke
category: Logic gates
summary: In Boolean functions and propositional calculus, the Sheffer stroke denotes a logical operation that is equivalent to the negation of the conjunction operation, expressed in ordinary language as "not both".
tags: logic gates, logical connectives, logic symbols, sheffer, stroke
---

In Boolean functions and propositional calculus, the Sheffer stroke denotes a logical operation that is equivalent to the negation of the conjunction operation, expressed in ordinary language as "not both". It is also called non-conjunction , alternative denial (since it says in effect that at least one of its operands is false), or NAND ("not and"). In digital electronics, it corresponds to the NAND gate. It is named after Henry Maurice Sheffer and written as or as or as or as in Polish notation by Łukasiewicz (but not as ||, often used to represent disjunction).
Its dual is the NOR operator (also known as the Peirce arrow, Quine dagger or Webb operator). Like its dual, NAND can be used by itself, without any other logical operator, to constitute a logical formal system (making NAND functionally complete). This property makes the NAND gate crucial to modern digital electronics, including its use in computer processor design.
## Definition
The non-conjunction is a logical operation on two logical values. It produces a value of true, if — and only if — at least one of the propositions is false.
## Truth table
The truth table of is as follows.
## Logical equivalences
The Sheffer stroke of and is the negation of their conjunction
By De Morgan's laws, this is also equivalent to the disjunction of the negations of and
## Alternative notations and names
Peirce was the first to show the functional completeness of non-conjunction (representing this as ) but did not publish his result. Peirce's editor added ) for non-disjunction. and non-disjunction in print at the first time and showed their functional completeness.
In 1929, Łukasiewicz used in for non-conjunction in his Polish notation.
An alternative notation for non-conjunction is . It is not clear who first introduced this notation, although the corresponding for non-disjunction was used by Quine in 1940.
## History
The stroke is named after Henry Maurice Sheffer, who in 1913 published a paper in the Transactions of the American Mathematical Society
## Functional completeness
The Sheffer stroke, taken by itself, is a functionally complete set of connectives. This can be seen from the fact that NAND does not possess any of the following five properties, each of which is required to be absent from, and the absence of all of which is sufficient for, at least one member of a set of functionally complete operators: truth-preservation, falsity-preservation, linearity, monotonicity, self-duality. (An operator is truth-preserving if its value is truth whenever all of its arguments are truth, or falsity-preserving if its value is falsity whenever all of its arguments are falsity.)
It can also be proved by first showing, with a truth table, that is truth-functionally equivalent to . Then, since is truth-functionally equivalent to ,

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/wiki/Sheffer_stroke
