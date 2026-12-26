---
title: Binomial coefficient
category: Combinatorics
summary: In mathematics, the binomial coefficients are the positive integers that occur as coefficients in the binomial theorem. Commonly, a binomial coefficient is indexed by a pair of integers and is written or .
tags: combinatorics, factorial and binomial topics, integer sequences, binomial, coefficient
---

In mathematics, the binomial coefficients are the positive integers that occur as coefficients in the binomial theorem. Commonly, a binomial coefficient is indexed by a pair of integers and is written or . It is the coefficient of the term in the polynomial expansion of the binomial power ; this coefficient can be computed by the multiplicative formula
which using factorial notation can be compactly expressed as
For example, the fourth power of is
and the binomial coefficient is the coefficient of the term.
Arranging the numbers in successive rows for gives a triangular array called Pascal's triangle, satisfying the recurrence relation
The binomial coefficients occur in many areas of mathematics, and especially in combinatorics. In combinatorics the symbol is usually read as " choose " because there are ways to choose an (unordered) subset of elements from a fixed set of elements. For example, there are ways to choose elements from , namely , , , , and .
The binomial coefficients can be extended to accept more general families of inputs. When is a nonnegative integer and is an integer such that or , it is common to define . If is a nonnegative integer and is any complex number, the first multiplicative formula above can be used to define . Many of the properties of binomial coefficients continue to hold in these more general contexts.
## History and notation
Andreas von Ettingshausen introduced the notation in 1826, although the numbers were known centuries earlier (see Pascal's triangle). Around 1150, the Indian mathematician Bhaskaracharya gave an exposition of binomial coefficients in his book Līlāvatī .
Alternative notations include , , , , , and , in all of which the stands for combinations or choices ; the notation means the number of ways to choose out of objects. Many calculators use variants of the because they can represent it on a single-line display. In this form the binomial coefficients are easily compared to the numbers of -permutations of , written as , etc.
## Definition and interpretations
For natural numbers (taken to include 0) and , the binomial coefficient can be defined as the coefficient of the monomial in the expansion of . The same coefficient also occurs (if ) in the binomial formula
(valid for any elements , of a commutative ring),
which explains the name "binomial coefficient".
Another occurrence of this number is in combinatorics, where it gives the number of ways, disregarding order, that objects can be chosen from among objects; more formally, the number of -element subsets (or -combinations) of an -element set. This number can be seen as equal to that of the first definition, independently of any of the formulas below to compute it: if in each of the factors of the power one temporarily labels the term with an index (running from to ), then each subset of indices gives after expansion a contribution , and the coefficient of that monomial in the result will be the number of such subsets. This shows in particular that is a natural number for any natural numbers and . There are many other combinatorial interpretations of binomial coefficients (counting problems for which the answer is given by a binomial coefficient expression), for instance the number of words formed of bits (digits 0 or 1) whose sum is is given by , while the number of ways to write where every is a nonnegative integer is given by . Most of these interpretations can be shown to be equivalent to counting -combinations.
## Computing the value of binomial coefficients
Several methods exist to compute the value of without actually expanding a binomial power or counting -combinations.
## Recursive formula
One method uses the recursive, purely additive formula
for all integers such that ,
with boundary values
for all integers .
The formula follows from considering the set and counting separately (a) the -element groupings that include a particular set element, say " ", in every group (since " " is already chosen to fill one spot in every group, we need only choose from the remaining ) and (b) all the -groupings that don't include " "; this enumerates all the possible -combinations of elements. It also follows from tracing the contributions to in . As there is zero or in , one might extend the definition beyond the above boundaries to include when either or . This recursive formula then allows the construction of Pascal's triangle, surrounded by white spaces where the zeros, or the trivial coefficients, would be.
## Multiplicative formula
A more efficient method to compute individual binomial coefficients is given by the formula
where the numerator of the first fraction, , is a falling factorial.
This formula is easiest to understand for the combinatorial interpretation of binomial coefficients.
The numerator gives the number of ways to select a sequence of distinct objects, retaining the order of selection, from a set of objects. The denominator counts the number of distinct sequences that define the same -combination when order is disregarded. This formula can also be stated in a recursive form. Using the "C" notation from above, , where . It is readily derived by evaluating and can intuitively be understood as starting at the leftmost coefficient of the -th row of Pascal's triangle, whose value is always , and recursively computing the next coefficient to its right until the -th one is reached.
Due to the symmetry of the binomial coefficients with regard to and , calculation of the above product, as well as the recursive relation, may be optimised by setting its upper limit to the smaller of and .
## Factorial formula
Finally, there is the compact form, often used in proofs and derivations, which makes repeated use of the familiar factorial function:
where denotes the factorial of . This formula follows from the multiplicative formula above by multiplying numerator and denominator by ; as a consequence it involves many factors common to numerator and denominator. It is less practical for explicit computation (in the case that is small and is large) unless common factors are first cancelled (in particular since factorial values grow very rapidly). The formula does exhibit a symmetry that is less evident from the multiplicative formula (though it is from the definitions)
which leads to a more efficient multiplicative computational routine. Using the falling factorial notation,
## Generalization and connection to the binomial series
The multiplicative formula allows the definition of binomial coefficients to be extended by replacing by an arbitrary number (negative, real, complex) or even an element of any commutative ring in which all positive integers are invertible:
With this definition one has a generalization of the binomial formula (with one of the variables set to 1), which justifies still calling the binomial coefficients:
This formula is valid for all complex numbers and with . It can also be interpreted as an identity of formal power series in , where it actually can serve as definition of arbitrary powers of power series with constant coefficient equal to 1; the point is that with this definition all identities hold that one expects for exponentiation, notably
If is a nonnegative integer , then all terms with are zero, and the infinite series becomes a finite sum, thereby recovering the binomial formula. However, for other values of , including negative integers and rational numbers, the series is really infinite.
## Pascal's triangle
Pascal's rule is the important recurrence relation
which can be used to prove by mathematical induction that is a natural number for all integer and all integer , a fact that is not immediately obvious from . To the left and right of Pascal's triangle, the entries (shown as blanks) are all zero.
Pascal's rule also gives rise to Pascal's triangle:
Row number contains the numbers for . It is constructed by first placing 1s in the outermost positions, and then filling each inner position with the sum of the two numbers directly above. This method allows the quick calculation of binomial coefficients without the need for fractions or multiplications. For instance, by looking at row number 5 of the triangle, one can quickly read off that
## Combinatorics and statistics
Binomial coefficients are of importance in combinatorics because they provide ready formulas for certain frequent counting problems:
- There are ways to choose elements from a set of elements. See Combination.
- There are ways to choose elements from a set of elements if repetitions are allowed. See Multiset.
- There are strings containing ones and zeros.
- There are strings consisting of ones and zeros such that no two ones are adjacent.
- The Catalan numbers are .
- The binomial distribution in statistics is .
## Binomial coefficients as polynomials
For any nonnegative integer , the expression can be written as a polynomial with denominator :
this presents a polynomial in with rational coefficients.
As such, it can be evaluated at any real or complex number to define binomial coefficients with such first arguments. These "generalized binomial coefficients" appear in Newton's generalized binomial theorem.
For each , the polynomial can be characterized as the unique degree polynomial satisfying and .
Its coefficients are expressible in terms of Stirling numbers of the first kind:
The derivative of can be calculated by logarithmic differentiation:
This can cause a problem when evaluated at integers from to , but using identities below we can compute the derivative as:
## Binomial coefficients as a basis for the space of polynomials
Over any field of characteristic 0 (that is, any field that contains the rational numbers), each polynomial of degree at most is uniquely expressible as a linear combination of binomial coefficients, because the binomial coefficients consist of one polynomial of each degree. The coefficient is the -th difference of the sequence , , , . Explicitly,
## Integer-valued polynomials
Each polynomial is integer-valued: it has an integer value at all integer inputs . (One way to prove this is by induction on using Pascal's identity.) Therefore, any integer linear combination of binomial coefficient polynomials is integer-valued too. Conversely, ( ) shows that any integer-valued polynomial is an integer linear combination of these binomial coefficient polynomials. More generally, for any subring of a characteristic 0 field , a polynomial in takes values in at all integers if and only if it is an -linear combination of binomial coefficient polynomials.
## Example
The integer-valued polynomial can be rewritten as
## Identities involving binomial coefficients
The factorial formula facilitates relating nearby binomial coefficients. For instance, if is a positive integer and is arbitrary, then
and, with a little more work,
We can also get
Moreover, the following may be useful:
For constant , we have the following recurrence:
To sum up, we have
## Sums of the binomial coefficients
The formula
says that the elements in the -th row of Pascal's triangle always add up to 2 raised to the -th power. This is obtained from the binomial theorem ( ) by setting and . The formula also has a natural combinatorial interpretation: the left side sums the number of subsets of of sizes , giving the total number of subsets. (That is, the left side counts the power set of .) However, these subsets can also be generated by successively choosing or excluding each element ; the independent binary choices (bit-strings) allow a total of choices. The left and right sides are two ways to count the same collection of subsets, so they are equal.
The formulas
and
follow from the binomial theorem after differentiating with respect to (twice for the latter) and then substituting .
The Chu–Vandermonde identity, which holds for any complex values and and any non-negative integer , is
and can be found by examination of the coefficient of in the expansion of using equation ( ). When , equation ( ) reduces to equation ( ). In the special case , using ( ), the expansion ( ) becomes (as seen in Pascal's triangle at right)
where the term on the right side is a central binomial coefficient.
Another form of the Chu–Vandermonde identity, which applies for any integers , , and satisfying , is
The proof is similar, but uses the binomial series expansion ( ) with negative integer exponents.
When , equation ( ) gives the hockey-stick identity
and its relative
Let denote the -th Fibonacci number.
Then
This can be proved by induction using ( ) or by Zeckendorf's representation. A combinatorial proof is given below.
## Multisections of sums
For integers and such that , series multisection gives the following identity for the sum of binomial coefficients:
For small , these series have particularly nice forms; for example,
## Partial sums
Although there is no closed formula for partial sums
of binomial coefficients, one can again use ( ) and induction to show that for ,
with special case
for . This latter result is also a special case of the result from the theory of finite differences that for any polynomial of degree less than ,
Differentiating ( ) times and setting yields this for
when ,
and the general case follows by taking linear combinations of these.
When is of degree less than or equal to ,
where is the coefficient of degree in .
More generally for ( ),
where and are complex numbers. This follows immediately applying ( ) to the polynomial instead of , and observing that still has degree less than or equal to , and that its coefficient of degree is d n a n .
The series is convergent for . This formula is used in the analysis of the German tank problem. It follows from which is proved by induction on .
## Identities with combinatorial proofs
Many identities involving binomial coefficients can be proved by combinatorial means. For example, for nonnegative integers , the identity
(which reduces to ( ) when ) can be given a double counting proof, as follows. The left side counts the number of ways of selecting a subset of with at least elements, and marking elements among those selected. The right side counts the same thing, because there are ways of choosing a set of elements to mark, and to choose which of the remaining elements of also belong to the subset.
In Pascal's identity
both sides count the number of -element subsets of : the two terms on the right side group them into those that contain element and those that do not.
The identity ( ) also has a combinatorial proof. The identity reads
Suppose you have empty squares arranged in a row and you want to mark (select) of them. There are ways to do this. On the other hand, you may select your squares by selecting squares from among the first and squares from the remaining squares; any from 0 to will work. This gives
Now apply ( ) to get the result.
If one denotes by the sequence of Fibonacci numbers, indexed so that , then the identity
has the following combinatorial proof. One may show by induction that counts the number of ways that a strip of squares may be covered by and tiles. On the other hand, if such a tiling uses exactly of the tiles, then it uses of the tiles, and so uses tiles total. There are ways to order these tiles, and so summing this coefficient over all possible values of gives the identity.
## Sum of coefficients row
The number of -combinations for all , , is the sum of the -th row (counting from 0) of the binomial coefficients. These combinations are enumerated by the 1 digits of the set of base 2 numbers counting from 0 to , where each digit position is an item from the set of .
## Dixon's identity
Dixon's identity is
or, more generally,
where , , and are non-negative integers.
## Continuous identities
Certain trigonometric integrals have values expressible in terms of binomial coefficients: For any ,
These can be proved by using Euler's formula to convert trigonometric functions to complex exponentials, expanding using the binomial theorem, and integrating term by term.
## Congruences
If is prime, then for every with .
More generally, this remains true if is any number and is such that all the numbers between 1 and are coprime to .
Indeed, we have
## Generating functions
These generating functions of and/or can be interpreted as actual functions defined by absolutely converging series when and/or are close enough to zero, but are not necessarily absolutely convergent series for arbitrary values of and/or .
## Ordinary generating functions
For a fixed , not necessarily an integer, the ordinary generating function of the sequence is
For a fixed non-negative integer , the ordinary generating function of the sequence , is
The bivariate generating function of the binomial coefficients is
A symmetric bivariate generating function of the binomial coefficients is
which is the same as the previous generating function after the substitution .
## Exponential generating function
A symmetric exponential bivariate generating function of the binomial coefficients is:
## Divisibility properties
In 1852, Kummer proved that if and are nonnegative integers and is a prime number, then the largest power of dividing equals , where is the number of carries when and are added in base .
Equivalently, the exponent of a prime in
equals the number of nonnegative integers such that the fractional part of is greater than the fractional part of . (For example, is not divisible by if every digit in the base- representation of is less than or equal to the corresponding digit in the base- representation of .) It can be deduced from this that is divisible by . In particular therefore it follows that divides for all positive integers and such that . However this is not true of higher powers of : for example 9 does not divide .
Any integer divides almost all binomial coefficients. More precisely, fix an integer and let denote the number of binomial coefficients with such that divides . Then
Since the number of binomial coefficients with is , this implies that the density of binomial coefficients divisible by goes to 1.
Binomial coefficients have divisibility properties related to least common multiples of consecutive integers. For example:
divides .
is a multiple of .
Another fact:
An integer is prime if and only if
all the intermediate binomial coefficients
are divisible by .
Proof:
When is prime, divides
for all
because is a natural number and divides the numerator but not the denominator.
When is composite, let be the smallest prime factor of and let . Then and
otherwise the numerator has to be divisible by , this can only be the case when is divisible by . But is divisible by , so does not divide and because is prime, we know that does not divide and so the numerator cannot be divisible by .
## Bounds and asymptotic formulas
The following bounds for hold for all values of and such that :
The first inequality follows from the fact that
and each of these terms in this product is . A similar argument can be made to show the second inequality. The final strict inequality is equivalent to , that is clear since the RHS is a term of the exponential series .
From the divisibility properties we can infer that
where both equalities can be achieved.
where is the binary entropy function. It can be further tightened to
for all .
## Both n and k large
Stirling's approximation yields the following approximation, valid when both tend to infinity:
Because the inequality forms of Stirling's formula also bound the factorials, slight variants on the above asymptotic approximation give exact bounds.
In particular, when is sufficiently large, one has
and . More generally, for and (again, by applying Stirling's formula to the factorials in the binomial coefficient),
If is large and is linear in , various precise asymptotic estimates exist for the binomial coefficient . For example, if then
where .
## much larger than
If is large and is (that is, if ), then
where again is the little o notation.
## Sums of binomial coefficients
A simple upper bound for the sum of binomial coefficients can be obtained using a rough estimate for the multiplicative formula for and then the binomial theorem:
More precise bounds are given by
valid for all integers with .
## Generalized binomial coefficients
The infinite product formula for the gamma function also gives an expression for binomial coefficients
which yields the asymptotic formulas
as .
This asymptotic behaviour is contained in the approximation
as well. (Here is the -th harmonic number and is the Euler–Mascheroni constant.)
Further, the asymptotic formula
hold true, whenever and for some complex number .
## Generalizations
## Generalization to multinomials
Binomial coefficients can be generalized to multinomial coefficients defined to be the number:
where
While the binomial coefficients represent the coefficients of , the multinomial coefficients
represent the coefficients of the polynomial
The case gives binomial coefficients:
The combinatorial interpretation of multinomial coefficients is distribution of distinguishable elements over (distinguishable) containers, each containing exactly k i elements, where is the index of the container.
Multinomial coefficients have many properties similar to those of binomial coefficients, for example the recurrence relation:
and symmetry:
where is a permutation of .
## Taylor series
Using Stirling numbers of the first kind the series expansion around any arbitrarily chosen point is
## Binomial coefficient with
The definition of the binomial coefficients can be extended to the case where is real and is integer.
In particular, the following identity holds for any non-negative integer :
This shows up when expanding into a power series using the Newton binomial series :
## Products of binomial coefficients
One can express the product of two binomial coefficients as a linear combination of binomial coefficients:
where the connection coefficients are multinomial coefficients. In terms of labelled combinatorial objects, the connection coefficients represent the number of ways to assign labels to a pair of labelled combinatorial objects—of weight and respectively—that have had their first labels identified, or glued together to get a new labelled combinatorial object of weight . (That is, to separate the labels into three portions to apply to the glued part, the unglued part of the first object, and the unglued part of the second object.) In this regard, binomial coefficients are to exponential generating series what falling factorials are to ordinary generating series.
The product of all binomial coefficients in the -th row of the Pascal triangle is given by the formula:
## Partial fraction decomposition
The partial fraction decomposition of the reciprocal is given by
## Newton's binomial series
Newton's binomial series, named after Sir Isaac Newton, is a generalization of the binomial theorem to infinite series:
The identity can be obtained by showing that both sides satisfy the differential equation .
The radius of convergence of this series is 1. An alternative expression is
where the identity
is applied.
## Multiset (rising) binomial coefficient
Binomial coefficients count subsets of prescribed size from a given set. A related combinatorial problem is to count multisets of prescribed size with elements drawn from a given set, that is, to count the number of ways to select a certain number of elements from a given set with the possibility of selecting the same element repeatedly. The resulting numbers are called multiset coefficients ; the number of ways to "multichoose" (i.e., choose with replacement) items from an element set is denoted .
To avoid ambiguity and confusion with 's main denotation in this article, let and .
Multiset coefficients may be expressed in terms of binomial coefficients by the rule
One possible alternative characterization of this identity is as follows:
We may define the falling factorial as
and the corresponding rising factorial as
so, for example,
Then the binomial coefficients may be written as
while the corresponding multiset coefficient is defined by replacing the falling with the rising factorial:
## Generalization to negative integers n
For any ,
In particular, binomial coefficients evaluated at negative integers are given by signed multiset coefficients. In the special case , this reduces to .
For example, if and , then and :
## Two real or complex valued arguments
The binomial coefficient is generalized to two real or complex valued arguments using the gamma function or beta function via
This definition inherits these following additional properties from :
moreover,
The resulting function has been little-studied, apparently first being graphed in . Notably, many binomial identities fail: but for positive (so negative). The behavior is quite complex, and markedly different in various octants (that is, with respect to the and axes and the line ), with the behavior for negative having singularities at negative integer values and a checkerboard of positive and negative regions:
- in the octant it is a smoothly interpolated form of the usual binomial, with a ridge ("Pascal's ridge").
- in the octant and in the quadrant the function is close to zero.
- in the quadrant the function is alternatingly very large positive and negative on the parallelograms with vertices
- in the octant the behavior is again alternatingly very large positive and negative, but on a square grid.
- in the octant it is close to zero, except for near the singularities.
## Generalization to q -series
The binomial coefficient has a -analog generalization known as the Gaussian binomial coefficient. These coefficients are polynomials in an indeterminate (traditionally denoted ) and have applications to many enumerative problems in combinatorics, such as counting the number of linear subspaces of a vector space over a finite field and counting the number of subsets of with certain symmetries (an instance of the cyclic sieving phenomenon).
## Generalization to infinite cardinals
The definition of the binomial coefficient can be generalized to infinite cardinals by defining:
where is some set with cardinality . One can show that the generalized binomial coefficient is well-defined, in the sense that no matter what set we choose to represent the cardinal number , will remain the same. For finite cardinals, this definition coincides with the standard definition of the binomial coefficient.
Assuming the Axiom of Choice, one can show that for any infinite cardinal .

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/wiki/Binomial_coefficient
