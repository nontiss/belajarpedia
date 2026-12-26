---
title: Transfer-matrix method (optics)
category: Physical optics
summary: The transfer-matrix method is a method used in optics and acoustics to analyze the propagation of electromagnetic or acoustic waves through a stratified medium — a stack of thin films.
tags: physical optics, neutron-related techniques, scattering theory, transfer, matrix
---

The transfer-matrix method is a method used in optics and acoustics to analyze the propagation of electromagnetic or acoustic waves through a stratified medium — a stack of thin films. This is, for example, relevant for the design of anti-reflective coatings and dielectric mirrors.
The reflection of light from a single interface between two media is described by the Fresnel equations. However, when there are multiple interfaces, such as in the figure, the reflections themselves are also partially transmitted and then partially reflected. Depending on the exact path length, these reflections can interfere destructively or constructively. The overall reflection of a layer structure is the sum of an infinite number of reflections.
The transfer-matrix method is based on the fact that, according to Maxwell's equations, there are simple continuity conditions for the electric field across boundaries from one medium to the next. If the field is known at the beginning of a layer, the field at the end of the layer can be derived from a simple matrix operation. A stack of layers can then be represented as a system matrix, which is the product of the individual layer matrices. The final step of the method involves converting the system matrix back into reflection and transmission coefficients.
## Formalism for electromagnetic waves
Below is described how the transfer matrix is applied to electromagnetic waves (for example light) of a given frequency propagating through a stack of layers at normal incidence. It can be generalized to deal with incidence at an angle, absorbing media, and media with magnetic properties. We assume that the stack layers are normal to the axis and that the field within one layer can be represented as the superposition of a left- and right-traveling wave with wave number ,
Because it follows from Maxwell's equation that electric field and magnetic field (its normalized derivative) must be continuous across a boundary, it is convenient to represent the field as the vector , where
Since there are two equations relating and to and , these two representations are equivalent. In the new representation, propagation over a distance into the positive direction of is described by the matrix belonging to the special linear group
and
Such a matrix can represent propagation through a layer if is the wave number in the medium and the thickness of the layer:
For a system with layers, each layer has a transfer matrix , where increases towards higher values. The system transfer matrix is then
Typically, one would like to know the reflectance and transmittance of the layer structure. If the layer stack starts at , then for negative , the field is described as
where is the amplitude of the incoming wave, the wave number in the left medium, and is the amplitude (not intensity!) reflectance coefficient of the layer structure. On the other side of the layer structure, the field consists of a right-propagating transmitted field
where is the amplitude transmittance, is the wave number in the rightmost medium, and is the total thickness. If and , then one can solve
in terms of the matrix elements of the system matrix and obtain
and
The transmittance and reflectance (i.e., the fractions of the incident intensity transmitted and reflected by the layer) are often of more practical use and are given by and , respectively (at normal incidence).
## Example
As an illustration, consider a single layer of glass with a refractive index n and thickness d suspended in air at a wave number k (in air). In glass, the wave number is . The transfer matrix is
The amplitude reflection coefficient can be simplified to
This configuration effectively describes a Fabry–Pérot interferometer or etalon: for , the reflection vanishes.
## Acoustic waves
It is possible to apply the transfer-matrix method to sound waves. Instead of the electric field E and its derivative H , the displacement u and the stress , where is the p-wave modulus, should be used.
## Abeles matrix formalism
The Abeles matrix method is a computationally fast and easy way to calculate the specular reflectivity from a stratified interface, as a function of the perpendicular momentum transfer, :
where is the angle of incidence/reflection of the incident radiation and is the wavelength of the radiation.
The measured reflectivity depends on the variation in the scattering length density ( )
profile, , perpendicular to the interface. Although the scattering length density profile
is normally a continuously varying function, the interfacial structure can often be well approximated
by a slab model in which layers of thickness ( ), scattering length density ( ) and roughness ( ) are sandwiched between the super- and sub-phases. One then uses a refinement procedure to minimise the differences between the theoretical and measured reflectivity curves, by changing the parameters that describe each layer.
In this description the interface is split into layers. Since the incident neutron beam
is refracted by each of the layers the wavevector , in layer , is given by:
The Fresnel reflection coefficient between layer and is then given by:
Because the interface between each layer is unlikely to be perfectly smooth the roughness/diffuseness of each interface modifies the Fresnel coefficient and is accounted for by an error function,
A phase factor, , is introduced, which accounts for the thickness of each layer.
where .
A characteristic matrix, is then calculated for each layer.
The resultant matrix is defined as the ordered product of these characteristic matrices
from which the reflectivity is calculated as:
## Application: a stack of flat layers
One can use two different transfer matrix methods to find the optical absorptance, reflectance, and transmittance of a stack of flat homogeneous dielectric and metallic layers at any angle of incidence.
The first method was published by Abelès in 1948
Each layer has a 2x2 matrix that describes how light is reflected, transmitted, phase shifted, and absorbed.
An alternative method was published by Pochi Yeh in 1977 using 2x2 interface and propagation matrices.
Although the two methods use different equations, they are based on the same principles and produce the same numerical results
The transfer matrix method is used extensively in the design of multi-layer anti-reflective coatings, highly reflective coatings, beam splitters, interferometers, neutral density filters and interference filters.
The following five steps show how to use the Yeh method.
The calculations are most easily done using a scientific programming language that supports complex variables and functions. The theoretical justifications are contained in the references at the end of this article
The stack consists of dielectric and/or metallic layers numbered 1 through .
The photons originate in source region 0 close to layer 1 at an angle relative to the stack normal.
Some fraction is reflected from the stack back into the source region.
Another fraction exits layer into transmission region at an angle .
If one or more layers are absorptive, a third fraction is absorbed in the stack.
## 1. Define the complex variables that characterize the different layers
The refractive index in layer at the wavelength of interest :
The relative permittivity in layer
The thickness of layer and are not used in the calculations.
The wave number for vacuum wavelength in layer
and must be in the same units.
Snell's law:
## 2. Compute all interface matrices for s and p polarized photons.
The s-polarized interface matrix for layers and is
The p-polarized interface matrix for layers and is
These interface matrices account for the reflection and transmission between layers and , in accordance with the Fresnel equations.
## 3. Compute all propagation matrices
The propagation matrix for layer of thickness is
This matrix phase shifts and attenuates the electric field in layer
Example: The transmitted power is proportional to the square of the attenuated field, so for the example of normal incidence in layer ,
which corresponds to the optical penetration distance .
## 4. Multiply the interface and propagation matrices (in the proper order)
The combined transfer matrices for s and p polarized photons are
The matrix multiplication must be done from right to left (first compute the product , then the product ), then the product , etc.). The order is critical since matrix multiplication is not commutative.
## 5. Compute the absorptance, reflectance, and transmittance of the stack
The combined transfer matrices contain the overall reflectance, transmission, and absorption of the stack
and account for multiple reflections.
The reflectance coefficients for s and p polarized photons are
The transmittance coefficients for s and p polarized photons are
The reflected powers for s and p polarized photons are
The reflected power for unpolarized light is the average
The transmitted powers for s and p polarized photons are
The transmitted power for unpolarized light is the average
The absorbed power is

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Transfer-matrix_method_%28optics%29&oldid=1373621922
