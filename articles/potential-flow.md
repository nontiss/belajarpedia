---
title: Potential flow
category: Fluid dynamics
summary: In fluid dynamics, potential flow or irrotational flow refers to the idealised, frictionless flow of a fluid. Flows of two kinds are visualised in this way:
tags: fluid dynamics, potential
---

In fluid dynamics, potential flow or irrotational flow refers to the idealised, frictionless flow of a fluid. Flows of two kinds are visualised in this way:
- The flow of an inviscid fluid
- The flow of a fluid of low viscosity, in regions that do not contain a boundary layer. See Prandtl hypothesis.
Potential flow describes the velocity field as the gradient of a scalar function: the velocity potential. As a result, a potential flow is characterized by an irrotational velocity field, which is a valid approximation for several applications. The irrotationality of a potential flow is due to the curl of the gradient of a scalar always being equal to zero.
In the case of an incompressible flow the velocity potential satisfies Laplace's equation, and potential theory is applicable. However, potential flows also have been used to describe compressible flows and Hele-Shaw flows. The potential flow approach occurs in the modeling of both stationary as well as nonstationary flows. Applications of potential flow include: the outer flow field for aerofoils, water waves, electroosmotic flow, and groundwater flow.
A region containing friction forces (described as shear forces and viscous forces) can be described as a region containing vorticity. For flows (or parts thereof) with strong vorticity effects, the potential flow approximation is not applicable. In flow regions where vorticity is known to be important, such as wakes and boundary layers, potential flow theory is not able to provide reasonable predictions of the flow. However, there are often large regions of a flow in which the assumption of irrotationality is valid, allowing the use of potential flow for various applications; these include flow around aircraft, groundwater flow, acoustics, water waves, and electroosmotic flow.
## Description and characteristics
In potential or irrotational flow, the vorticity vector field is zero, i.e.,
where is the velocity field and is the vorticity field. Like any vector field having zero curl, the velocity field can be expressed as the gradient of certain scalar, say which is called the velocity potential , since the curl of the gradient is always zero. We therefore have
The velocity potential is not uniquely defined since one can add to it an arbitrary function of time, say , without affecting the relevant physical quantity which is . The non-uniqueness is usually removed by suitably selecting appropriate initial or boundary conditions satisfied by and as such the procedure may vary from one problem to another.
In potential flow, the circulation around any simply-connected contour is zero. This can be shown using the Stokes theorem,
where is the line element on the contour and is the area element of any surface bounded by the contour. In multiply-connected space (say, around a contour enclosing solid body in two dimensions or around a contour enclosing a torus in three-dimensions) or in the presence of concentrated vortices, (say, in the so-called irrotational vortices or point vortices, or in smoke rings), the circulation need not be zero. In the former case, Stokes theorem cannot be applied and in the later case, is non-zero within the region bounded by the contour. Around a contour encircling an infinitely long solid cylinder with which the contour loops times, we have
where is a cyclic constant. This example belongs to a doubly-connected space. In an -tuply connected space, there are such cyclic constants, namely,
## Incompressible flow
In case of an incompressible flow — for instance of a liquid, or a gas at low Mach numbers; but not for sound waves — the velocity has zero divergence:
where is expressed as a function of the velocity magnitude . For a polytropic gas, , where is the specific heat ratio and is the stagnation enthalpy. In two dimensions, the equation simplifies to
Validity: As it stands, the equation is valid for any inviscid potential flows, irrespective of whether the flow is subsonic or supersonic (e.g. Prandtl–Meyer flow). However in supersonic and also in transonic flows, shock waves can occur which can introduce entropy and vorticity into the flow making the flow rotational. Nevertheless, there are two cases for which potential flow prevails even in the presence of shock waves, which are explained from the (not necessarily potential) momentum equation written in the following form
where is the specific enthalpy, is the vorticity field, is the temperature and is the specific entropy. Since in front of the leading shock wave, we have a potential flow, Bernoulli's equation shows that is constant, which is also constant across the shock wave (Rankine–Hugoniot conditions) and therefore we can write
1) When the shock wave is of constant intensity, the entropy discontinuity across the shock wave is also constant i.e., and therefore vorticity production is zero. Shock waves at the pointed leading edge of two-dimensional wedge or three-dimensional cone (Taylor–Maccoll flow) has constant intensity. 2) For weak shock waves, the entropy jump across the shock wave is a third-order quantity in terms of shock wave strength and therefore can be neglected. Shock waves in slender bodies lies nearly parallel to the body and they are weak.
Nearly parallel flows: When the flow is predominantly unidirectional with small deviations such as in flow past slender bodies, the full equation can be further simplified. Let be the mainstream and consider small deviations from this velocity field. The corresponding velocity potential can be written as where characterizes the small departure from the uniform flow and satisfies the linearized version of the full equation. This is given by
where is the constant Mach number corresponding to the uniform flow. This equation is valid provided is not close to unity. When is small (transonic flow), we have the following nonlinear equation
where is the critical value of Landau derivative and is the specific volume. The transonic flow is completely characterized by the single parameter , which for polytropic gas takes the value . Under hodograph transformation, the transonic equation in two-dimensions becomes the Euler–Tricomi equation.
## Unsteady flow
The continuity and the (potential flow) momentum equations for unsteady flows are given by
The first integral of the (potential flow) momentum equation is given by
where is an arbitrary function. Without loss of generality, we can set since is not uniquely defined. Combining these equations, we obtain
Substituting here results in
Nearly parallel flows: As in before, for nearly parallel flows, we can write (after introducing a recaled time )
provided the constant Mach number is not close to unity. When is small (transonic flow), we have the following nonlinear equation
Sound waves: In sound waves, the velocity magnitude (or the Mach number) is very small, although the unsteady term is now comparable to the other leading terms in the equation. Thus neglecting all quadratic and higher-order terms and noting that in the same approximation, is a constant (for example, in polytropic gas ), we have
which is a linear wave equation for the velocity potential . Again the oscillatory part of the velocity vector is related to the velocity potential by , while as before is the Laplace operator, and is the average speed of sound in the homogeneous medium. Note that also the oscillatory parts of the pressure and density each individually satisfy the wave equation, in this approximation.
## Applicability and limitations
Potential flow does not include all the characteristics of flows that are encountered in the real world. Potential flow theory cannot be applied for viscous internal flows, Incompressible potential flow also makes a number of invalid predictions, such as d'Alembert's paradox, which states that the drag on any object moving through an infinite fluid otherwise at rest is zero. More precisely, potential flow cannot account for the behaviour of flows that include a boundary layer.
The basic idea is to use a holomorphic (also called analytic) or meromorphic function , which maps the physical domain to the transformed domain . While , , and are all real valued, it is convenient to define the complex quantities
Now, if we write the mapping as
then, writing in polar coordinates as , we have
## Line source and sink
A line source or sink of strength ( for source and for sink) is given by the potential
where in fact is the volume flux per unit length across a surface enclosing the source or sink. The velocity field in polar coordinates are
i.e., a purely radial flow.
## Line vortex
A line vortex of strength is given by
where is the circulation around any simple closed contour enclosing the vortex. The velocity field in polar coordinates are
i.e., a purely azimuthal flow.
## Analysis for three-dimensional incompressible flows
For three-dimensional flows, complex potential cannot be obtained.
## Point source and sink
The velocity potential of a point source or sink of strength ( for source and for sink) in spherical polar coordinates is given by
where in fact is the volume flux across a closed surface enclosing the source or sink. The velocity field in spherical polar coordinates are

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/wiki/Potential_flow
