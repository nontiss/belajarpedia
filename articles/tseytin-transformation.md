---
title: Tseytin transformation
category: Logic gates
summary: The Tseytin transformation , alternatively written Tseitin transformation , takes as input an arbitrary combinatorial logic circuit and produces an equisatisfiable boolean formula in conjunctive normal form (CNF).
tags: logic gates, logic in computer science, tseytin, transformation
---

The Tseytin transformation , alternatively written Tseitin transformation , takes as input an arbitrary combinatorial logic circuit and produces an equisatisfiable boolean formula in conjunctive normal form (CNF). The length of the formula is linear in the size of the circuit. Input vectors that make the circuit output "true" are in 1-to-1 correspondence with assignments that satisfy the formula. This reduces the problem of circuit satisfiability on any circuit (including any formula) to the satisfiability problem on 3-CNF formulas. It was discovered by the Russian scientist Grigori Tseitin.
## Motivation
The naive approach is to write the circuit as a Boolean expression, and use De Morgan's law and the distributive property to convert it to CNF. However, this can result in an exponential increase in equation size. The Tseytin transformation outputs a formula whose size grows linearly relative to the input circuit's.
## Approach
The output equation is the constant 1 set equal to an expression. This expression is a conjunction of sub-expressions, where the satisfaction of each sub-expression enforces the proper operation of a single gate in the input circuit. The satisfaction of the entire output expression thus enforces that the entire input circuit is operating properly.
For each gate, a new variable representing its output is introduced. A small pre-calculated CNF expression that relates the inputs and outputs is appended (via the "and" operation) to the output expression. Note that inputs to these gates can be either the original literals or the introduced variables representing outputs of sub-gates.
Though the output expression contains more variables than the input, it remains equisatisfiable , meaning that it is satisfiable if, and only if, the original input equation is satisfiable. When a satisfying assignment of variables is found, those assignments for the introduced variables can simply be discarded.
A final clause is appended with a single literal: the final gate's output variable. If this literal is complemented, then the satisfaction of this clause enforces the output expression's to false; otherwise the expression is forced true.
## Examples
Consider the following formula
Consider all subformulas (excluding simple variables):
Introduce a new variable for each subformula:
Conjunct all substitutions and the substitution for :
All substitutions can be transformed into CNF, e.g.
## Gate sub-expressions
Listed are some of the possible sub-expressions that can be created for various logic gates. In an operation expression, C acts as an output; in a CNF sub-expression, C acts as a new Boolean variable. For each operation, the CNF sub-expression is true if and only if C adheres to the contract of the Boolean operation for all possible input values.
## Simple combinatorial logic
The following circuit returns true when at least some of its inputs are true, but not more than two at a time. It implements the equation . A variable is introduced for each gate's output; here each is marked in red:
Notice that the output of the inverter with x as an input has two variables introduced. While this is redundant, it does not affect the equisatisfiability of the resulting equation. Now substitute each gate with its appropriate CNF sub-expression:
The final output variable is gate8 so to enforce that the output of this circuit be true, one final simple clause is appended:
(gate8). Combining these equations results in the final instance of SAT:
- (gate1 ∨ x1) ∧ ( ∨ ) ∧ ( ∨ gate1) ∧ ( ∨ x2) ∧
- ( ∨ gate2 ∨ ) ∧ (gate3 ∨ x2) ∧ ( ∨ ) ∧ ( ∨ x1) ∧
- ( ∨ gate3) ∧ ( ∨ gate4 ∨ ) ∧ (gate5 ∨ x2) ∧
- ( ∨ ) ∧ ( ∨ gate5) ∧ ( ∨ x3) ∧
- ( ∨ gate6 ∨ ) ∧ (gate7 ∨ ) ∧ (gate7 ∨ ) ∧
- (gate2 ∨ ∨ gate4) ∧ (gate8 ∨ ) ∧ (gate8 ∨ ) ∧
- (gate6 ∨ ∨ gate7) ∧ (gate8) = 1
One possible satisfying assignment of these variables is:
The values of the introduced variables are usually discarded, but they can be used to trace the logic path in the original circuit. Here, indeed meets the criteria for the original circuit to output true. To find a different answer, the clause (x1 ∨ x2 ∨ ) can be appended and the SAT solver executed again.
## Derivation
Presented is one possible derivation of the CNF sub-expression for some chosen gates:
## OR gate
An OR gate with two inputs A and B and one output C satisfies the following conditions:
- if the output C is true, then at least one of its inputs A or B is true,
- if the output C is false, then both its inputs A and B are false.
We can express these two conditions as the conjunction of two implications:
Replacing the implications with equivalent expressions involving only conjunctions, disjunctions, and negations yields
which is nearly in conjunctive normal form already. Distributing the rightmost clause twice yields
and applying the associativity of conjunction gives the CNF formula
## NOT gate
The NOT gate is operating properly when its input and output oppose each other. That is:
- if the output C is true, the input A is false,
- if the output C is false, the input A is true.
Express these conditions as an expression that must be satisfied:
## NOR gate
The NOR gate is operating properly when the following conditions hold:
- if the output C is true, then neither A or B are true,
- if the output C is false, then at least one of A and B were true.
Express these conditions as an expression that must be satisfied:
## Intuitionistic logic
A related clausification technique is used in automated theorem proving for intuitionistic propositional logic. The theorem prover intuit of Claessen and Rosén, which follows a satisfiability modulo theories approach, introduces new propositional variables to name subformulas, as in the Tseytin transformation. It reduces an input formula to a sequent consisting of flat clauses , implication clauses and a goal atom , where are sets of atoms and are atoms. The input formula is intuitionistically valid if and only if is derivable from the clauses. For flat clauses alone, intuitionistic and classical derivability of an atom coincide, so these can be handled by a classical SAT solver. The implication clauses require additional intuitionistic reasoning, which is incorporated into the SMT-based proof search and permits the construction of Kripke countermodels.
## Example
Consider the formula , which is valid classically but not intuitionistically; added to intuitionistic logic as an axiom, it yields Gödel–Dummett logic, an intermediate logic. Introduce new variables and for the subformulas and , and a goal atom . The formula is intuitionistically valid if and only if is derivable from the clauses
Classically, the implication clauses are equivalent to and . If holds, the second clause gives ; if holds, the first gives . If neither holds, both and hold, giving both and . Thus holds, and so does . Intuitionistically, is not derivable: take a Kripke model with a root and two incomparable successors and , where hold in , hold in , and no atoms are forced at . All clauses are forced at , but is not. The intuitionistic content of the problem lies entirely in the implication clauses.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Tseytin_transformation&oldid=1387958357
