---
title: Hessenberg matrix
category: Matrices (mathematics)
summary: In linear algebra, a Hessenberg matrix is a special kind of square matrix, one that is "almost" triangular.
tags: matrices (mathematics), hessenberg, matrix
---

In linear algebra, a Hessenberg matrix is a special kind of square matrix, one that is "almost" triangular. To be exact, an upper Hessenberg matrix has zero entries below the first subdiagonal, and a lower Hessenberg matrix has zero entries above the first superdiagonal. They are named after Karl Hessenberg.
A Hessenberg decomposition is a matrix decomposition of a matrix into a unitary matrix and a Hessenberg matrix such that where denotes the conjugate transpose.
## Definitions
## Upper Hessenberg matrix
A square matrix is said to be in upper Hessenberg form or to be an upper Hessenberg matrix if for all with . In it has the following structure:
An upper Hessenberg matrix is called unreduced if all subdiagonal entries are nonzero, i.e. if for all .
## Lower Hessenberg matrix
A square matrix is said to be in lower Hessenberg form or to be a lower Hessenberg matrix if its transpose is an upper Hessenberg matrix or equivalently if for all with . In it has the following structure:
A lower Hessenberg matrix is called unreduced if all superdiagonal entries are nonzero, i.e. if for all .
## Examples
Consider the following matrices.
The matrix is an upper unreduced Hessenberg matrix, is a lower unreduced Hessenberg matrix and is a lower Hessenberg matrix but is not unreduced.
## Computer programming
Many linear algebra algorithms require significantly less computational effort when applied to triangular matrices, and this improvement often carries over to Hessenberg matrices as well. If the constraints of a linear algebra problem do not allow a general matrix to be conveniently reduced to a triangular one, reduction to Hessenberg form is often the next best thing. In fact, reduction of any matrix to a Hessenberg form can be achieved in a finite number of steps (for example, through Householder's transformation of unitary similarity transforms). Subsequent reduction of Hessenberg matrix to a triangular matrix can be achieved through iterative procedures, such as shifted QR-factorization. In eigenvalue algorithms, the Hessenberg matrix can be further reduced to a triangular matrix through Shifted QR-factorization combined with deflation steps. Reducing a general matrix to a Hessenberg matrix and then reducing further to a triangular matrix, instead of directly reducing a general matrix to a triangular matrix, often economizes the arithmetic involved in the QR algorithm for eigenvalue problems.
## Reduction to Hessenberg matrix
## Householder transformations
Any matrix can be transformed into a Hessenberg matrix by a similarity transformation using Householder transformations. The following procedure for such a transformation is adapted from A Second Course In Linear Algebra by Garcia & Horn .
Let be any real or complex matrix, then let be the submatrix of constructed by removing the first row in and let be the first column of . Construct the Householder matrix where
This Householder matrix will map to a unit complex number multiple of and as such, the block matrix will map the matrix to the matrix which has only zeros below the second entry of the first column. Now construct Householder matrix in a similar manner as such that maps the first column of to a unit complex number multiple of , where is the submatrix of constructed by removing the first row and the first column of , then let which maps to the matrix which has only zeros below the first and second entry of the subdiagonal. Now construct and then in a similar manner, but for the matrix constructed by removing the first row and first column of and proceed as in the previous steps. Continue like this for a total of steps.
By construction of , the first columns of any matrix are invariant under multiplication by from the right. Hence, any matrix can be transformed to an upper Hessenberg matrix by a similarity transformation of the form .
## Jacobi (Givens) rotations
A Jacobi rotation (also called Givens rotation) is an orthogonal matrix transformation in the form
where , , is the Jacobi rotation matrix with all matrix elements equal zero except for
One can zero the matrix element by choosing
the rotation angle to satisfy the equation
Now, the sequence of such Jacobi rotations with the following
reduces the matrix to the lower Hessenberg form.
## Properties
For , every matrix is both upper Hessenberg, and lower Hessenberg.
The product of a Hessenberg matrix with a triangular matrix is again Hessenberg. More precisely, if is upper Hessenberg and is upper triangular, then and are upper Hessenberg. The Hessenberg matrix can be presented in a Jordan canonical form, with confluent Vandermonde matrix as the similarity matrix (chapter 1.4.2 of ).
A matrix that is both upper Hessenberg and lower Hessenberg is a tridiagonal matrix, of which the Jacobi matrix is an important example. This includes the symmetric or Hermitian Hessenberg matrices. A Hermitian matrix can be reduced to tri-diagonal real symmetric matrices.
## Hessenberg operator
The Hessenberg operator is an infinite dimensional Hessenberg matrix. It commonly occurs as the generalization of the Jacobi operator to a system of orthogonal polynomials for the space of square-integrable holomorphic functions over some domain—that is, a Bergman space. In this case, the Hessenberg operator is the right-shift operator , given by
The eigenvalues of each principal submatrix of the Hessenberg operator are given by the characteristic polynomial for that submatrix. These polynomials are called the Bergman polynomials, and provide an orthogonal polynomial basis for Bergman space.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/wiki/Hessenberg_matrix
