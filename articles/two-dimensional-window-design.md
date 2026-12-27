---
title: Two-dimensional window design
category: Multidimensional signal processing
summary: Windowing is a process where an index-limited sequence has its maximum energy concentrated in a finite frequency interval.
tags: multidimensional signal processing, applied mathematics, dimensional, window, design
---

Windowing is a process where an index-limited sequence has its maximum energy concentrated in a finite frequency interval. This can be extended to an N -dimension where the N -D window has the limited support and maximum concentration of energy in a separable or non-separable N -D passband. The design of an N -dimensional window particularly a 2-D window finds applications in various fields such as spectral estimation of multidimensional signals, design of circularly symmetric and quadrantally symmetric non-recursive 2D filters, design of optimal convolution functions, image enhancement so as to reduce the effects of data-dependent processing artifacts, optical apodization and antenna array design.
## Two-dimensional window
Due to the various applications of multi-dimensional signal processing, the various design methodologies of 2-D windows is of critical importance in order to facilitate these applications mentioned above, respectively.
Consider a two-dimensional window function (or window array ) with its Fourier transform denoted by . Let and denote the impulse and frequency response of an ideal filter and and denote the impulse and frequency response of a filter approximating the ideal filter, then we can approximate by . Since has an infinite extent it can be approximated as a finite impulse response by multiplying with a window function as shown below
and in the Fourier domain
Approach I
One of the methods of deriving the 2-D window is from the outer product of two 1-D windows, i.e., The property of separability is exploited in this approach. The window formed has a square region of support and is separable in the two variables. In order to understand this approach, consider 1-D Kaiser window whose window function is given by
then the corresponding 2-D function is given by
where:
- N is the length of the 1-D sequence,
- I 0 is the zeroth-order modified Bessel function of the first kind,
- α is an arbitrary, non-negative real number that determines the shape of the window. In the frequency domain, it determines the trade-off between main-lobe width and side lobe level, which is a central decision in window design.
The Fourier transform of is the outer product of the Fourier transforms of . Hence .
Approach II
Another method of extending the 1-D window design to a 2-D design is by sampling a circularly rotated 1-D continuous window function. In approach II, the spatial-domain signal is rotated whereas in this approach the 1-D window is rotated in a different domain (e.g., frequency-signal).
Thus the Fourier transform of the 2-D window function is given by
The 2-D window function can be obtained by computing the inverse inverse Fourier transform of .
Another way to show the type-preserving rotation is when the relation is satisfied. This implies that a slice of the frequency response of 2-D window is equal to that of the 1-D window where the orientation of is arbitrary. In spatial domain, this relation is given by . This implies that a slice of the frequency response is the same as the Fourier transform of the one-directional integration of the 2-D window .
The advantage of this approach is that the individual features of 1-D window response are well preserved in the obtained 2-D window response . Also, the circular symmetry is improved considerably in a discrete system. The drawback is that it's computationally inefficient due to the requirement of 2-D inverse Fourier transform and hence less useful in practice. Each coefficient of the resulting 2-D window is the linear combination of coefficients of the corresponding 1-D window with integer or power of 2 weighting.
Consider a case of even length, then the frequency response of the 1-D window of length N can be written as
Consider the McClellan transformation:
which is equivalent to
Substituting the above, we get the frequency response of the corresponding 2-D window
From the above equation, the coefficients of the 2-D window can be obtained.
To illustrate this approach, consider the Tseng window. The 1-D Tseng window of weights can be written as
By implementing this approach, the frequency response of the 2-D McClellan-transformed Tseng window is given by
where are the 2-D Tseng window coefficients.
This window finds applications in antenna array design for the detection of AM signals.
The advantages include simple and efficient design, nearly circularly symmetric frequency response of the 2-D window, preserving of the 1-D window prototype features. However, when this approach is used for FIR filter design it was observed that the 2-D filters designed were not as good as those originally proposed by McClellan.
## 2-D window functions
Using the above approaches, the 2-D window functions for few of the 1-D windows are as shown below. When Hankel transform is used to find the frequency response of the window function, it is difficult to represent it in a closed form. Except for rectangular window and Bartlett window, the other window functions are represented in their original integral form. The two-dimensional window function is represented as with a region of support given by where the window is set to unity at origin and for Using the Hankel transform, the frequency response of the window function is given by
where is Bessel function identity.
## Rectangular window
The two-dimensional version of a circularly symmetric rectangular window is as given below
The window is cylindrical with the height equal to one and the base equal to 2a. The vertical cross-section of this window is a 1-D rectangular window. The frequency response of the window after substituting the window function as defined above, using the Hankel transform, is as shown below
## Bartlett window
The two-dimensional mathematical representation of a Bartlett window is as shown below
The window is cone-shaped with its height equal to 1 and the base is a circle with its radius 2a. The vertical cross-section of this window is a 1-D triangle window. The Fourier transform of the window using the Hankel transform is as shown below
## Kaiser window
The 2-D Kaiser window is represented by
The cross-section of the 2-D window gives the response of a 1-D Kaiser Window function. The Fourier transform of the window using the Hankel transform is as shown below

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Two-dimensional_window_design&oldid=1314138747
