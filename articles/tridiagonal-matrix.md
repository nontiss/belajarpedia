---
title: Tridiagonal matrix
category: Sparse matrices
summary: In linear algebra, a tridiagonal matrix is a band matrix that has nonzero elements only on the main diagonal, the subdiagonal/lower diagonal (the first diagonal below this), and the supradiagonal/upper diagonal (the first diagonal above the
tags: sparse matrices, tridiagonal, matrix
---

In linear algebra, a tridiagonal matrix is a band matrix that has nonzero elements only on the main diagonal, the subdiagonal/lower diagonal (the first diagonal below this), and the supradiagonal/upper diagonal (the first diagonal above the main diagonal). For example, the following matrix is tridiagonal:
The determinant of a tridiagonal matrix is given by the continuant of its elements.
An orthogonal transformation of a symmetric (or Hermitian) matrix to tridiagonal form can be done with the Lanczos algorithm.
## Properties
A tridiagonal matrix is a matrix that is both upper and lower Hessenberg matrix. In particular, a tridiagonal matrix is a direct sum of p 1×1 and q 2×2 matrices such that — the dimension of the tridiagonal. Although a general tridiagonal matrix is not necessarily symmetric or Hermitian, many of those that arise when solving linear algebra problems have one of these properties. Furthermore, if a real tridiagonal matrix A satisfies a k , k +1 a k +1, k > 0 for all k , so that the signs of its entries are symmetric, then it is similar to a Hermitian matrix, by a diagonal change of basis matrix. Hence, its eigenvalues are real. If we replace the strict inequality by a k , k +1 a k +1, k ≥ 0, then by continuity, the eigenvalues are still guaranteed to be real, but the matrix need no longer be similar to a Hermitian matrix.
The set of all n × n tridiagonal matrices forms a 3 n −2 dimensional vector space.
Many linear algebra algorithms require significantly less computational effort when applied to diagonal matrices, and this improvement often carries over to tridiagonal matrices as well.
## Determinant
The determinant of a tridiagonal matrix A of order n can be computed from a three-term recurrence relation. Write f 1 = | a 1 | = a 1 (i.e., f 1 is the determinant of the 1×1 matrix consisting only of a 1 ), and let
The sequence ( f i ) is called the continuant and satisfies the recurrence relation
with initial values f 0 = 1 and f −1 = 0. The cost of computing the determinant of a tridiagonal matrix using this formula is linear in n , while the cost is cubic for a general matrix.
## Inversion
The inverse of a non-singular tridiagonal matrix T
is given by
where the θ i satisfy the recurrence relation
with initial conditions θ 0 = 1, θ 1 = a 1 and the φ i satisfy
with initial conditions φ n +1 = 1 and φ n = a n .
Closed form solutions can be computed for special cases such as symmetric matrices with all diagonal and off-diagonal elements equal or Toeplitz matrices and for the general case as well.
In general, the inverse of a tridiagonal matrix is a semiseparable matrix and vice versa. The inverse of a symmetric tridiagonal matrix can be written as a single-pair matrix (a.k.a. generator-representable semiseparable matrix ) of the form
where
with
## Solution of linear system
A system of equations Ax = b for can be solved by an efficient form of Gaussian elimination when A is tridiagonal called tridiagonal matrix algorithm, requiring O ( n ) operations.
## Eigenvalues
When a tridiagonal matrix is also Toeplitz, there is a simple closed-form solution for its eigenvalues, namely:
A real symmetric tridiagonal matrix has real eigenvalues, and all the eigenvalues are distinct (simple) if all off-diagonal elements are nonzero. Numerous methods exist for the numerical computation of the eigenvalues of a real symmetric tridiagonal matrix to arbitrary finite precision, typically requiring operations for a matrix of size , although fast algorithms exist which (without parallel computation) require only .
As a side note, an unreduced symmetric tridiagonal matrix is a matrix containing non-zero off-diagonal elements of the tridiagonal, where the eigenvalues are distinct while the eigenvectors are unique up to a scale factor and are mutually orthogonal.
## Similarity to symmetric tridiagonal matrix
For unsymmetric or nonsymmetric tridiagonal matrices one can compute the eigendecomposition using a similarity transformation.
Given a real tridiagonal, nonsymmetric matrix
where .
Assume that each product of off-diagonal entries is positive and define a transformation matrix by
The similarity transformation yields a symmetric tridiagonal matrix by:
A tridiagonal matrix can also be stored more efficiently than a general matrix by using a special storage scheme. For instance, the LAPACK Fortran package stores an unsymmetric tridiagonal matrix of order n in three one-dimensional arrays, one of length n containing the diagonal elements, and two of length n − 1 containing the subdiagonal and superdiagonal elements.
## Applications
The discretization in space of the one-dimensional diffusion or heat equation for
using second order central finite differences with Dirichlet boundary condition results in
with discretization constant . The matrix is tridiagonal with and , and so is also a Toeplitz matrix.
When considering instead Neumann boundary condition, the second derivative operator is approximated by the matrix which is tridiagonal but not Toeplitz.
Note that when considering Periodic boundary conditions, the discretization of the second derivative operator gives rise to a matrix that is not tridiagonal, even if the same stencil is used.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/wiki/Tridiagonal_matrix
