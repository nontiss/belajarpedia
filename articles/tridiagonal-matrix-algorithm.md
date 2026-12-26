---
title: Tridiagonal matrix algorithm
category: Numerical linear algebra
summary: In numerical linear algebra, the tridiagonal matrix algorithm , also known as the Thomas algorithm (named after Llewellyn Thomas), is a simplified form of Gaussian elimination that can be used to solve tridiagonal systems of equations.
tags: numerical linear algebra, articles with example basic code, tridiagonal, matrix, algorithm
---

In numerical linear algebra, the tridiagonal matrix algorithm , also known as the Thomas algorithm (named after Llewellyn Thomas), is a simplified form of Gaussian elimination that can be used to solve tridiagonal systems of equations. A tridiagonal system for n unknowns may be written as
where and .
For such systems, the solution can be obtained in operations instead of required by Gaussian elimination. A first sweep eliminates the 's, and then an (abbreviated) backward substitution produces the solution. Examples of such matrices commonly arise from the discretization of 1D Poisson equation and natural cubic spline interpolation.
Thomas' algorithm is not stable in general, but is so in several special cases, such as when the matrix is diagonally dominant (either by rows or columns) or symmetric positive definite; If stability is required in the general case, Gaussian elimination with partial pivoting (GEPP) is recommended instead.
## Method
The forward sweep consists of the computation of new coefficients as follows, denoting the new coefficients with primes:
and
The solution is then obtained by back substitution:
The method above does not modify the original coefficient vectors, but must also keep track of the new coefficients. If the coefficient vectors may be modified, then an algorithm with less bookkeeping is:
For do
followed by the back substitution
The implementation as a C function, which uses scratch space to avoid modifying its inputs for a-c, allowing them to be reused:
## Derivation
The derivation of the tridiagonal matrix algorithm is a special case of Gaussian elimination.
Suppose that the unknowns are , and that the equations to be solved are:
Consider modifying the second ( ) equation with the first equation as follows:
which would give:
Note that has been eliminated from the second equation. Using a similar tactic with the modified second equation on the third equation yields:
This time was eliminated. If this procedure is repeated until the row; the (modified) equation will involve only one unknown, . This may be solved for and then used to solve the equation, and so on until all of the unknowns are solved for.
Clearly, the coefficients on the modified equations get more and more complicated if stated explicitly. By examining the procedure, the modified coefficients (notated with tildes) may instead be defined recursively:
To further hasten the solution process, may be divided out (if there's no division by zero risk), the newer modified coefficients, each notated with a prime, will be:
This gives the following system with the same unknowns and coefficients defined in terms of the original ones above:
The last equation involves only one unknown. Solving it in turn reduces the next last equation to one unknown, so that this backward substitution can be used to find all of the unknowns:
## Variants
In some situations, particularly those involving periodic boundary conditions, a slightly perturbed form of the tridiagonal system may need to be solved:
In this case, we can make use of the Sherman–Morrison formula to avoid the additional operations of Gaussian elimination and still use the Thomas algorithm. The method requires solving a modified non-cyclic version of the system for both the input and a sparse corrective vector, and then combining the solutions. This can be done efficiently if both solutions are computed at once, as the forward portion of the pure tridiagonal matrix algorithm can be shared.
If we indicate by:
Then the system to be solved is:
In this case the coefficients and are, generally speaking, non-zero, so their presence does not allow to apply the Thomas algorithm directly. We can therefore consider and as following:
Where is a parameter to be chosen. The matrix can be reconstructed as . The solution is then obtained in the following way: first we solve two tridiagonal systems of equations applying the Thomas algorithm:
Then we reconstruct the solution using the Shermann-Morrison formula:
The implementation as a C function, which uses scratch space to avoid modifying its inputs for a-c, allowing them to be reused:
There is also another way to solve the slightly perturbed form of the tridiagonal system considered above. Let us consider two auxiliary linear systems of dimension :
For convenience, we additionally define and . We can now find the solutions and applying Thomas algorithm to the two auxiliary tridiagonal system.
The solution can be then represented in the form:
Indeed, multiplying each equation of the second auxiliary system by , adding with the corresponding equation of the first auxiliary system and using the representation , we immediately see that equations number through of the original system are satisfied; it only remains to satisfy equation number . To do so, consider formula for and and substitute and into the first equation of the original system. This yields one scalar equation for :
As such, we find:
The implementation as a C function, which uses scratch space to avoid modifying its inputs for a-c, allowing them to be reused:
In both cases the auxiliary systems to be solved are genuinely tri-diagonal, so the overall computational complexity of solving system remains linear with the respect to the dimension of the system , that is arithmetic operations.
In other situations, the system of equations may be block tridiagonal (see block matrix), with smaller submatrices arranged as the individual elements in the above matrix system (e.g., the 2D Poisson problem). Simplified forms of Gaussian elimination have been developed for these situations.
The textbook Numerical Mathematics by Alfio Quarteroni, Sacco and Saleri, lists a modified version of the algorithm which avoids some of the divisions (using instead multiplications), which is beneficial on some computer architectures.
Parallel tridiagonal solvers have been published for many vector and parallel architectures, including GPUs
For an extensive treatment of parallel tridiagonal and block tridiagonal solvers see

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Tridiagonal_matrix_algorithm&oldid=1360743422
