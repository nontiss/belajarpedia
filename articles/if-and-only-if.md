---
title: If and only if
category: Logical connectives
summary: In logic and related fields such as mathematics and philosophy, " if and only if " (often shortened as " iff ") states that the truth values of two statements are equal.
tags: logical connectives, mathematical terminology, necessity and sufficiency
---

In logic and related fields such as mathematics and philosophy, " if and only if " (often shortened as " iff ") states that the truth values of two statements are equal. It is paraphrased by the biconditional, a logical connective between statements. The biconditional is true in two cases, where either both statements are true or both are false. The connective is biconditional (a statement of material equivalence ), and can be likened to the standard material conditional ("only if", equal to "if ... then") combined with its converse ("if"); hence the name. The result is that the truth of either one of the connected statements requires the truth of the other (i.e. either both statements are true, or both are false), though it is controversial whether the connective thus defined is properly rendered by the English "if and only if"—with its pre-existing meaning. For example, P if and only if Q means that P is true whenever Q is true, and the only case in which P is true is if Q is also true, whereas in the case of P if Q , there could be other scenarios where P is true and Q is false.
In writing, phrases commonly used as alternatives to P "if and only if" Q include: "P exactly when Q" and "P just if Q". Some authors regard "iff" as unsuitable in formal writing; others consider it a "borderline case" and tolerate its use. In logical formulae, logical symbols, such as and , are used instead of these phrases; see below.
## Definition
The truth table of P Q is as follows:
It is equivalent to that produced by the XNOR gate, and opposite to that produced by the XOR gate.
## Usage
## Notation
The corresponding logical symbols are " ", " ", and sometimes "iff". These are usually treated as equivalent. However, some texts of mathematical logic (particularly those on first-order logic, rather than propositional logic) make a distinction between these, in which the first, , is used as a symbol in logic formulas, while or is used in reasoning about those logic formulas (e.g., in metalogic). In Łukasiewicz's Polish notation, it is the prefix symbol .
Another term for the logical connective, i.e., the symbol in logic formulas, is exclusive nor.
In TeX, "if and only if" is shown as a long double arrow: via command \iff or \Longleftrightarrow .
## Proofs
In most logical systems, one proves a statement of the form "P iff Q" by proving either "if P, then Q" and "if Q, then P", or "if P, then Q" and "if not-P, then not-Q". Proving these pairs of statements sometimes leads to a more natural proof, since there are no obvious conditions under which one would infer a biconditional directly. An alternative is to prove the disjunction "(P and Q) or (not-P and not-Q)", which itself can be inferred directly from either of its disjuncts—that is, because "iff" is truth-functional, "P iff Q" follows if P and Q have been shown to be both true, or both false.
## Origin of iff and pronunciation
Usage of the abbreviation "iff" first appeared in print in John L. Kelley's 1955 book General Topology . Its invention is often credited to Paul Halmos, who wrote "I invented 'iff,' for 'if and only if'—but I could never believe I was really its first inventor."
It is somewhat unclear how "iff" was meant to be pronounced. In current practice, the single 'word' "iff" is almost always read as the four words "if and only if". However, in the preface of General Topology , Kelley suggests that it should be read differently: "In some cases where mathematical content requires 'if and only if' and euphony demands something less I use Halmos' 'iff . The authors of one discrete mathematics textbook suggest: "Should you need to pronounce iff, really hang on to the 'ff' so that people hear the difference from 'if , implying that "iff" could be pronounced as .
## Usage in definitions
Conventionally, definitions are "if and only if" statements; some texts – such as Kelley's General Topology – follow this convention, and use "if and only if" or iff in definitions of new terms. However, this usage of "if and only if" is relatively uncommon and overlooks the linguistic fact that the "if" of a definition is interpreted as meaning "if and only if". The majority of textbooks, research papers and articles (including English Wikipedia articles) follow the linguistic convention of interpreting "if" as "if and only if" whenever a mathematical definition is involved (as in "a topological space is compact if every open cover has a finite subcover"). Moreover, in the case of a recursive definition, the only if half of the definition is interpreted as a sentence in the metalanguage stating that the sentences in the definition of a predicate are the only sentences determining the extension of the predicate.
## In terms of Euler diagrams
Euler diagrams show logical relationships among events, properties, and so forth. "P only if Q", "if P then Q", and "P→Q" all mean that P is a subset, either proper or improper, of Q. "P if Q", "if Q then P", and Q→P all mean that Q is a proper or improper subset of P. "P if and only if Q" and "Q if and only if P" both mean that the sets P and Q are identical to each other.
## More general usage
Iff is used outside the field of logic as well. Wherever logic is applied, especially in mathematical discussions, it has the same meaning as above: it is an abbreviation for if and only if , indicating that one statement is both necessary and sufficient for the other. This is an example of mathematical jargon (although, as noted above, if is more often used than iff in statements of definition).
The elements of X are all and only the elements of Y means: "For any z in the domain of discourse, z is in X if and only if z is in Y ."
## When "if" means "if and only if"
In their Artificial Intelligence: A Modern Approach , Russell and Norvig note that it is often more natural to express if and only if as if together with a "database (or logic programming) semantics". They give the example of the English sentence "Richard has two brothers, Geoffrey and John".
In a database or logic program, this could be represented simply by two sentences:
- Brother(Richard, Geoffrey).
- Brother(Richard, John).
The database semantics interprets the database (or program) as containing all and only the knowledge relevant for problem solving in a given domain. It interprets only if as expressing in the metalanguage that the sentences in the database represent the only knowledge that should be considered when drawing conclusions from the database.
In first-order logic with the standard semantics, the same English sentence would need to be represented, using if and only if , with only if interpreted in the object language, in some such form as:
- X(Brother(Richard, X) iff X = Geoffrey or X = John).
- Geoffrey ≠ John.
Compared with the standard semantics for first-order logic, the database semantics has a more efficient implementation. Instead of reasoning with sentences of the form:
- conclusion iff conditions
it uses sentences of the form:
- conclusion if conditions
to reason forwards from conditions to conclusions or backwards from conclusions to conditions .
The database semantics is analogous to the legal principle expressio unius est exclusio alterius (the express mention of one thing excludes all others). Moreover, it underpins the application of logic programming to the representation of legal texts and legal reasoning.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/wiki/If_and_only_if
