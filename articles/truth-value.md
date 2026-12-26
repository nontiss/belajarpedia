---
title: Truth value
category: Concepts in logic
summary: In logic and mathematics, a truth value , sometimes called a logical value , is a value indicating the relation of a proposition to truth, which in classical logic has only two possible values ( true or false ).
tags: concepts in logic, propositions, logical truth, truth, value
---

In logic and mathematics, a truth value , sometimes called a logical value , is a value indicating the relation of a proposition to truth, which in classical logic has only two possible values ( true or false ). Truth values are used in computing as well as various types of logic.
## Computing
In some programming languages, any expression can be evaluated in a context that expects a Boolean data type. Typically (though this varies by programming language) expressions like the number zero, the empty string, empty lists, and null are treated as false, and strings with content (like "abc"), other numbers, and objects evaluate to true. Sometimes these classes of expressions are called falsy and truthy . For example, in Lisp, nil, the empty list, is treated as false, and all other values are treated as true. In C, the number 0 or 0.0 is false, and all other values are treated as true.
In JavaScript, the empty string ( "" ), null , undefined , NaN , +0 , −0 and false are sometimes called falsy (of which the complement is truthy ) to distinguish between strictly type-checked and coerced Booleans (see also: JavaScript syntax). As opposed to Python, empty containers (arrays, maps, sets) are considered truthy. Languages such as PHP also use this approach.
## Classical logic
In classical logic, with its intended semantics, the truth values are true (denoted by or the verum ), and untrue or false (denoted by or the falsum ); that is, classical logic is a two-valued logic. This set of two values is also called the Boolean domain. Corresponding semantics of logical connectives are truth functions, whose values are expressed in the form of truth tables. Logical biconditional becomes the equality binary relation, and negation becomes a bijection which permutes true and false. Conjunction and disjunction are dual with respect to negation, which is expressed by De Morgan's laws:
Propositional variables become variables in the Boolean domain. Assigning values for propositional variables is referred to as valuation.
All possible combinations of values :
## Intuitionistic and constructive logic
Whereas in classical logic truth values form a Boolean algebra, in intuitionistic logic, and more generally, constructive mathematics, the truth values form a Heyting algebra. Such truth values may express various aspects of validity, including locality, temporality, or computational content.
For example, one may use the open sets
of a topological space as intuitionistic truth values, in which case the truth value of a formula expresses where the formula holds, not whether it holds.
In realizability truth values are sets of programs, which can be understood as computational evidence of validity of a formula. For example, the truth value of the statement "for every number there is a prime larger than it" is the set of all programs that take as input a number , and output a prime larger than .
In category theory, truth values appear as the elements of the subobject classifier. In particular, in an elementary topos every formula of higher-order logic may be assigned a truth value in the subobject classifier.
Even though a Heyting algebra may have many elements, this should not be understood as there being truth values that are neither true nor false, because intuitionistic logic proves ("it is not the case that is neither true nor false").
In intuitionistic type theory, the Curry–Howard correspondence exhibits an equivalence of propositions and types, according to which validity is equivalent to inhabitation of a type.
For other notions of intuitionistic truth values, see Brouwer–Heyting–Kolmogorov interpretation and .
## Multi-valued logic
Multi-valued logics (such as fuzzy logic and relevance logic) allow for more than two truth values, possibly containing some internal structure. For example, on the unit interval such structure is a total order; this may be expressed as the existence of various degrees of truth.
## Algebraic semantics
Not all logical systems are truth-valuational in the sense that logical connectives may be interpreted as truth functions. For example, intuitionistic logic lacks a complete set of truth values because its semantics, the Brouwer–Heyting–Kolmogorov interpretation, is specified in terms of provability conditions, and not directly in terms of the necessary truth of formulae.
But even non-truth-valuational logics can associate values with logical formulae, as is done in algebraic semantics . The algebraic semantics of intuitionistic logic is given in terms of Heyting algebras, compared to Boolean algebra semantics of classical propositional calculus.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Truth_value&oldid=1377468573
