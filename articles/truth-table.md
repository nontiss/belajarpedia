---
title: Truth table
category: Boolean algebra
summary: A truth table is a mathematical table used in logic—specifically in connection with Boolean algebra, Boolean functions, and propositional calculus—which sets out the functional values of logical expressions on each of their functional argum
tags: boolean algebra, mathematical tables, semantics, truth, table
---

A truth table is a mathematical table used in logic—specifically in connection with Boolean algebra, Boolean functions, and propositional calculus—which sets out the functional values of logical expressions on each of their functional arguments, that is, for each combination of values taken by their logical variables. In particular, truth tables can be used to show whether a propositional expression is true for all legitimate input values, that is, logically valid.
A truth table has one column for each input variable (for example, A and B), and one final column showing the result of the logical operation that the table represents (for example, XOR ). Each row of the truth table contains one possible configuration of the input variables (for instance, A=true, B=false), and the result of the operation for those values.
A proposition's truth table is a graphical representation of its truth function. The truth function can be more useful for mathematical purposes, although the same information is encoded in both.
Ludwig Wittgenstein is generally credited with inventing and popularizing the truth table in his Tractatus Logico-Philosophicus , which was completed in 1918 and published in 1921. Such a system was also independently proposed in 1921 by Emil Leon Post.
## History
Irving Anellis's research shows that C.S. Peirce appears to be the earliest logician (in 1883) to devise a truth table matrix.
From the summary of Anellis's paper:
## Alternating method
Lee Archie, a professor at Lander University, recommends this procedure, which is commonly followed in published truth-tables:
- Write out the number of variables (corresponding to the number of statements) in alphabetical order.
- The number of lines needed is 2 n where n is the number of variables. (E. g., with three variables, 2 3 = 8).
- Start in the right-hand column and alternate 's and 's until you run out of lines.
- Then move left to the next column and alternate pairs of 's and 's until you run out of lines.
- Then continue to the next left-hand column and double the numbers of 's and 's until completed.
This method results in truth-tables such as the following table for , produced by Stephen Cole Kleene:
## Combinatorial method
Colin Howson, on the other hand, believes that "it is a good practical rule" to do the following: to start with all Ts, then all the ways (three) two Ts can be combined with one F, then all the ways (three) one T can be combined with two Fs, and then finish with all Fs. If a compound is built up from n distinct sentence letters, its truth table will have 2 n rows, since there are two ways of assigning T or F to the first letter, and for each of these there will be two ways of assigning T or F to the second, and for each of these there will be two ways of assigning T or F to the third, and so on, giving 2.2.2. ..., n times, which is equal to 2 n . For example, one value, , may be used with an XOR gate to conditionally invert another value, . In other words, when is false, the output is , and when is true, the output is . The function table for this would look like:
Similarly, a 4-to-1 multiplexer with select inputs and , data inputs , , and , and output (as displayed in the image) would have this function table:
## Sentential operator truth tables
## Overview table
Here is an extended truth table giving definitions of all sixteen possible truth functions of two Boolean variables p and q :
where
- T = true.
- F = false.
- The Com row indicates whether an operator, op , is commutative – .
- The Assoc row indicates whether an operator, op , is associative – .
- The Adj row shows the operator op2 such that .
- The Neg row shows the operator op2 such that .
- The Dual row shows the dual operation obtained by interchanging T with F, and AND with OR.
- The L id row shows the operator's left identities if it has any values such that .
- The R id row shows the operator's right identities if it has any values such that .
## Wittgenstein table
In proposition 5.101 of the Tractatus Logico-Philosophicus , Wittgenstein listed the table above as follows:
- }T || T || F || F
!scope=row | q
For example, the table
- }T || T || F || F
!scope=row | q
!scope=row | 11
represents the truth table for Material implication. Logical operators can also be visualized using Venn diagrams.
## Nullary operations
There are 2 nullary operations:
- Always true
- Never true, unary falsum
## Logical true
The output value is always true, because this operator has zero operands and therefore no input values
}T
## Logical false
The output value is never true: that is, always false, because this operator has zero operands and therefore no input values
}T
## Unary operations
There are 2 unary operations:
- Unary identity
- Unary negation
## Logical identity
Logical identity is an operation on one logical value p, for which the output value remains p.
The truth table for the logical identity operator is as follows:
}T
## Logical negation
Logical negation is an operation on one logical value, typically the value of a proposition, that produces a value of true if its operand is false and a value of false if its operand is true.
The truth table for NOT p (also written as ¬p , Np , Fpq , or ~p ) is as follows:
}T
## Binary operations
There are 16 possible truth functions of two binary variables, each operator has its own name.
## Logical conjunction (AND)
Logical conjunction is an operation on two logical values, typically the values of two propositions, that produces a value of true if both of its operands are true.
The truth table for p AND q (also written as p ∧ q , Kpq , p & q , or p q ) is as follows:
}T || T || T
In ordinary language terms, if both p and q are true, then the conjunction p ∧ q is true. For all other assignments of logical values to p and to q the conjunction p ∧ q is false.
It can also be said that if p , then p ∧ q is q , otherwise p ∧ q is p .
## Logical disjunction (OR)
Logical disjunction is an operation on two logical values, typically the values of two propositions, that produces a value of true if at least one of its operands is true.
The truth table for p OR q (also written as p ∨ q , Apq , p || q , or p + q ) is as follows:
}T || T || T
Stated in English, if p , then p ∨ q is p , otherwise p ∨ q is q .
## Logical implication
Logical implication and the material conditional are both associated with an operation on two logical values, typically the values of two propositions, which produces a value of false if the first operand is true and the second operand is false, and a value of true otherwise.
The truth table associated with the logical implication p implies q (symbolized as p ⇒ q , or more rarely Cpq ) is as follows:
}T || T || T
The truth table associated with the material conditional if p then q (symbolized as p → q ) is as follows:
}T || T || T
p ⇒ q and p → q are equivalent to ¬p ∨ q .
## Logical equality
Logical equality (also known as biconditional or exclusive nor) is an operation on two logical values, typically the values of two propositions, that produces a value of true if both operands are false or both operands are true.
The truth table for p XNOR q (also written as p ↔ q , Epq , p = q , or p ≡ q ) is as follows:
}T || T || T
So p EQ q is true if p and q have the same truth value (both true or both false), and false if they have different truth values.
## Exclusive disjunction
Exclusive disjunction is an operation on two logical values, typically the values of two propositions, that produces a value of true if one but not both of its operands is true.
The truth table for p XOR q (also written as Jpq , or p ⊕ q ) is as follows:
}T || T || F
For two propositions, XOR can also be written as (p ∧ ¬q) ∨ (¬p ∧ q).
## Logical NAND
The logical NAND is an operation on two logical values, typically the values of two propositions, that produces a value of false if both of its operands are true. In other words, it produces a value of true if at least one of its operands is false.
The truth table for p NAND q (also written as p ↑ q , Dpq , or p | q ) is as follows:
}T || T || F
It is frequently useful to express a logical operation as a compound operation, that is, as an operation that is built up or composed from other operations. Many such compositions are possible, depending on the operations that are taken as basic or "primitive" and the operations that are taken as composite or "derivative".
In the case of logical NAND, it is clearly expressible as a compound of NOT and AND.
The negation of a conjunction: ¬( p ∧ q ), and the disjunction of negations: (¬ p ) ∨ (¬ q ) can be tabulated as follows:
}T || T || T || F || F || F || F
## Logical NOR
The logical NOR is an operation on two logical values, typically the values of two propositions, that produces a value of true if both of its operands are false. In other words, it produces a value of false if at least one of its operands is true. ↓ is also known as the Peirce arrow after its inventor, Charles Sanders Peirce, and is a Sole sufficient operator.
The truth table for p NOR q (also written as p ↓ q , or Xpq ) is as follows:
}T || T || F
The negation of a disjunction ¬( p ∨ q ), and the conjunction of negations (¬ p ) ∧ (¬ q ) can be tabulated as follows:
}T || T || T || F || F || F || F
Inspection of the tabular derivations for NAND and NOR, under each assignment of logical values to the functional arguments p and q , produces the identical patterns of functional values for ¬( p ∧ q ) as for (¬ p ) ∨ (¬ q ), and for ¬( p ∨ q ) as for (¬ p ) ∧ (¬ q ). Thus the first and second expressions in each pair are logically equivalent, and may be substituted for each other in all contexts that pertain solely to their logical values.
This equivalence is one of De Morgan's laws.
## Works cited

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Truth_table&oldid=1384621587
