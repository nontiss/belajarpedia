---
title: Ackermann function
category: Arithmetic
summary: In computability theory, the Ackermann function , named after Wilhelm Ackermann, is one of the simplest and earliest-discovered examples of a total computable function that is not primitive recursive.
tags: arithmetic, large integers, special functions, ackermann, function
---

In computability theory, the Ackermann function , named after Wilhelm Ackermann, is one of the simplest and earliest-discovered examples of a total computable function that is not primitive recursive. All primitive recursive functions are total and computable, but the Ackermann function illustrates that not all total computable functions are primitive recursive. It is essentially constructed by diagonalizing a sequence of primitive recursive functions selected from the Grzegorczyk hierarchy. This makes the Ackermann function the first limit point of the fast-growing hierarchy.
After Ackermann's publication of his function (which had three non-negative integer arguments), many authors modified it to suit various purposes, so that today "the Ackermann function" may refer to any of numerous variants of the original function. One common version is the two-argument Ackermann–Péter function developed by Rózsa Péter and Raphael Robinson. This function is defined from the recurrence relation with appropriate base cases. Its value grows very rapidly; for example, results in , an integer with 19,729 decimal digits.
## History
In the late 1920s, the mathematicians Gabriel Sudan and Wilhelm Ackermann, students of David Hilbert, were studying the foundations of computation. Both Sudan and Ackermann are credited with discovering total computable functions (termed simply "recursive" in some references) that are not primitive recursive. Sudan published the lesser-known Sudan function, then shortly afterwards and independently, in 1928, Ackermann published his function (from Greek, the letter phi ). Ackermann's three-argument function, , is defined such that for , it reproduces the basic operations of addition, multiplication, and exponentiation as
and for it extends these basic operations in a way that can be compared to the hyperoperations:
(Aside from its historic role as a total-computable-but-not-primitive-recursive function, Ackermann's original function is seen to extend the basic arithmetic operations beyond exponentiation, although not as seamlessly as do variants of Ackermann's function that are specifically designed for that purpose—such as Goodstein's hyperoperation sequence.)
In On the Infinite , David Hilbert first hypothesized that the Ackermann function was not primitive recursive, but it was Ackermann, Hilbert's personal secretary and former student, who actually proved the hypothesis in his paper On Hilbert's Construction of the Real Numbers .
Rózsa Péter and Raphael Robinson later developed a two-variable version of the Ackermann function that became preferred by almost all authors.
The generalized hyperoperation sequence, e.g. , is a version of the Ackermann function as well.
In 1963 R. Creighton Buck based an intuitive two-variable variant on the hyperoperation sequence:
Compared to most other versions, Buck's function has no unessential offsets:
Many other versions of Ackermann function have been investigated.
## Definition
## Definition: as m -ary function
Ackermann's original three-argument function is defined recursively as follows for nonnegative integers and :
Of the various two-argument versions, the one developed by Péter and Robinson (called "the" Ackermann function by most authors) is defined for nonnegative integers and as follows:
The Ackermann function has also been expressed in relation to the hyperoperation sequence:
or, written in Knuth's up-arrow notation (extended to integer indices ):
or, equivalently, in terms of Buck's function F:
By induction on , one can show that for all .
## Definition: as iterated 1-ary function
Define as the n -th iterate of :
Iteration is the process of composing a function with itself a certain number of times. Function composition is an associative operation, so .
Conceiving the Ackermann function as a sequence of unary functions, one can set .
The function then becomes a sequence of unary functions, defined from iteration:
## Computation
## Computation by LOOP program
The functions fit into the (finite-level) fast-growing hierarchy (FGH) of functions
The following inequality holds:
For fixed , the function can be computed by a LOOP program of nesting depth :
The function can also be computed by a LOOP-k program. (The program (schema) is not listed here.)
It is obvious that , not being a primitive recursive function see below , cannot be computed by a LOOP program.
## Computation by term rewriting system, based on 2-ary function
The recursive definition of the Ackermann function can naturally be transposed to a term rewriting system (TRS).
The definition of the 2-ary Ackermann function leads to the obvious reduction rules
Example
Compute
The reduction sequence is
To compute one can use a stack, which initially contains the elements .
Then repeatedly the two top elements are replaced according to the rules
Schematically, starting from :
WHILE stackLength <> 1
POP 2 elements;
PUSH 1 or 2 or 3 elements, applying the rules r1, r2, r3
The pseudocode is published in .
For example, on input ,
Remarks
- The leftmost-innermost strategy is implemented in 225 computer languages on Rosetta Code.
- For all the computation of takes no more than steps.
- pointed out that in the computation of the maximum length of the stack is , as long as .
Their own algorithm, inherently iterative, computes within time and within space.
## Computation by TRS, based on iterated 1-ary function
The definition of the iterated 1-ary Ackermann functions leads to different reduction rules
As function composition is associative, instead of rule r6 one can define
Like in the previous section the computation of can be implemented with a stack.
Initially the stack contains the three elements .
Then repeatedly the three top elements are replaced according to the rules this computation is more efficient in that respect.
## Computation by TRS, based on hyperoperators
As — or — showed explicitly, the Ackermann function can be expressed in terms of the hyperoperation sequence:
or, after removal of the constant 2 from the parameter list, in terms of Buck's function
Buck's function , a variant of Ackermann function by itself, can be computed with the following reduction rules:
Instead of rule b6 one can define the rule
To compute the Ackermann function it suffices to add three reduction rules
These rules take care of the base case , the alignment and the fudge (-3).
Example
Compute
- These considerations concern the recursion depth only. Either way of iterating leads to the same number of reduction steps, involving the same rules (when the rules b6 and b7 are considered "the same"). The reduction of for instance converges in 35 steps: 12 × b1, 4 × b2, 1 × b3, 4 × b5, 12 × b6/b7, 1 × r9, 1 × r10. The modus iterandi only affects the order in which the reduction rules are applied.
- A real gain of execution time can only be achieved by not recalculating subresults over and over again. Memoization is an optimization technique where the results of function calls are cached and returned when the same inputs occur again. See for instance . published a cunning algorithm that computes within time and within space.
## Huge numbers
To demonstrate how the computation of results in many steps and in a large number: This hierarchy grows strictly faster with increasing , and every primitive recursive function is eventually bounded above by some . This can be shown by structural induction on the definitions of primitive recursive functions.
However, the Ackermann function eventually exceeds every ; for every , there exists such that for all sufficiently large . Thus, grows faster than any primitive recursive function and is therefore not primitive recursive.
## Inverse
Since the function considered above grows very rapidly, its inverse function, f , grows very slowly. This inverse Ackermann function f −1 is usually denoted by α . In fact, α ( n ) is less than 5 for any practical input size n , since is on the order of .
This inverse appears in the time complexity of some algorithms, such as the disjoint-set data structure and Chazelle's algorithm for minimum spanning trees. Sometimes Ackermann's original function or other variations are used in these settings, but they all grow at similarly high rates. In particular, some modified functions simplify the expression by eliminating the −3 and similar terms.
A two-parameter variation of the inverse Ackermann function can be defined as follows, where is the floor function:
This function arises in more precise analyses of the algorithms mentioned above, and gives a more refined time bound. In the disjoint-set data structure, m represents the number of operations while n represents the number of elements; in the minimum spanning tree algorithm, m represents the number of edges while n represents the number of vertices. Several slightly different definitions of exist; for example, is sometimes replaced by n , and the floor function is sometimes replaced by a ceiling.
Other studies might define an inverse function of one where m is set to a constant, such that the inverse applies to a particular row.
The inverse of the Ackermann function is primitive recursive, since it is graph primitive recursive, and it is upper bounded by a primitive recursive function.
## Usage
## In computational complexity
The Ackermann function appears in the time complexity of some algorithms, such as vector addition systems and Petri net reachability, thus showing they are computationally infeasible for large instances.
The of the Ackermann function appears in some time complexity results. For instance, the disjoint-set data structure takes amortized time per operation proportional to the inverse Ackermann function, and cannot be made faster within the cell-probe model of computational complexity.
## In discrete geometry
Certain problems in discrete geometry related to Davenport–Schinzel sequences have complexity bounds in which the inverse Ackermann function appears. For instance, for line segments in the plane, the unbounded face of the arrangement of the segments has complexity , and some systems of line segments have an unbounded face of complexity .
## As a benchmark
The Ackermann function, due to its definition in terms of extremely deep recursion, can be used as a benchmark of a compiler's ability to optimize recursion. The first published use of Ackermann's function in this way was in 1970 by Dragoș Vaida and, almost simultaneously, in 1971, by Yngve Sundblad.
Sundblad's seminal paper was taken up by Brian Wichmann (co-author of the Whetstone benchmark) in a trilogy of papers written between 1975 and 1982.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/wiki/Ackermann_function
