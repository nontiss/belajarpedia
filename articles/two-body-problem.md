---
title: Two-body problem
category: Orbits
summary: In classical mechanics, the two-body problem is used to calculate and predict the motion of two massive bodies that are orbiting each other in space.
tags: orbits, dynamical systems, problem
---

In classical mechanics, the two-body problem is used to calculate and predict the motion of two massive bodies that are orbiting each other in space. The problem assumes that the two bodies are perfect spheres that never collide with one another and that all external forces are negligible compared to the force of interaction between the two bodies.
The most prominent example of the classical two-body problem is the gravitational case (see also Kepler problem), arising in astronomy for predicting the orbits (or escapes from orbit) of objects such as satellites, planets, and stars. A two-point-particle model of such a system nearly always describes its behavior well enough to provide useful insights and predictions.
A simpler "one-body" model, the "central-force problem", treats one object as the immobile source of a force acting on the other. One then seeks to predict the motion of the single remaining mobile object. Such an approximation can give useful results when one object is much more massive than the other (as with a light planet orbiting a heavy star, where the star can be treated as essentially stationary).
However, the one-body approximation is usually unnecessary except as a stepping stone. For many forces, including gravitational ones, the general version of the two-body problem can be , allowing it to be solved completely, and giving a solution simple enough to be used effectively.
By contrast, the three-body problem (and, more generally, the n -body problem for n > 2) cannot be solved generally, except in special cases.
## Results for prominent cases
## Gravitation and other inverse-square examples
The two-body problem is interesting in astronomy because pairs of astronomical objects are often moving rapidly in arbitrary directions (so their motions become interesting), widely separated from one another (so they will not collide) and even more widely separated from other objects (so outside influences will be small enough to be ignored safely).
Under the force of gravity, each member of a pair of such objects will orbit their mutual center of mass in an elliptical pattern, unless they are moving fast enough to escape one another entirely, in which case their paths will diverge along other planar conic sections. If one object is very much heavier than the other, it will move far less than the other with reference to the shared center of mass. The mutual center of mass may even be inside the larger object.
For the derivation of the solutions to the problem, see Classical central-force problem or Kepler problem.
In principle, the same solutions apply to macroscopic problems involving objects interacting not only through gravity, but also through any conservative force obeying the inverse-square law, with electrostatic attraction being an obvious physical example. In practice, such problems rarely arise. Except perhaps in experimental apparatus or other specialized equipment, we rarely encounter electrostatically interacting objects which are moving fast enough, and in such a direction, as to avoid colliding, and/or which are isolated enough from their surroundings.
The dynamical system of a two-body system under the influence of torque turns out to be a Sturm-Liouville equation.
## Inapplicability to subatomic systems
Although we can describe the repulsion and attraction of particles in the atom using the same laws that apply to the leaves of an electroscope, we need quantum mechanics to predict how the particles will behave under those forces. Most behavior of subatomic systems cannot be predicted under the classical assumptions underlying this article or using the mathematics here.
Electrons in an atom are sometimes described as "orbiting" its nucleus, following an early conjecture of Niels Bohr (this is the source of the term "orbital"). However, electrons don't actually orbit nuclei in any meaningful sense, and quantum mechanics are necessary for any useful understanding of the electron's real behavior. Solving the classical two-body problem for an electron orbiting an atomic nucleus is misleading and does not produce many useful insights.
## Reduction to two independent, one-body problems
The complete two-body problem can be solved by re-formulating it as two one-body problems: a trivial one and one that involves solving for the motion of one particle in an external potential. Since many one-body problems can be solved exactly, the corresponding two-body problem can also be solved.
Let and be the vector positions of the two bodies, and m 1 and m 2 be their masses. The goal is to determine the trajectories and for all times t , given the initial positions and and the initial velocities and .
When applied to the two masses, Newton's second law states that
where F 12 is the force on mass 1 due to its interactions with mass 2, and F 21 is the force on mass 2 due to its interactions with mass 1. The two dots on top of the x position vectors denote their second derivative with respect to time, or their acceleration vectors.
Adding and subtracting these two equations decouples them into two one-body problems, which can be solved independently. Adding equations (1) and ( ) results in an equation describing the center of mass (barycenter) motion. By contrast, subtracting equation (2) from equation (1) results in an equation that describes how the vector between the masses changes with time. The solutions of these independent one-body problems can be combined to obtain the solutions for the trajectories and .
Let be the position of the center of mass (barycenter) of the system. Addition of the force equations (1) and (2) yields
where we have used Newton's third law and where
The resulting equation:
shows that the velocity of the center of mass is constant, from which follows that the total momentum is also constant (conservation of momentum). Hence, the position of the center of mass can be determined at all times from the initial positions and velocities.
## Displacement vector motion (2nd one-body problem)
Dividing both force equations by the respective masses, subtracting the second equation from the first, and rearranging gives the equation
where we have again used Newton's third law and where is the displacement vector from mass 2 to mass 1, as defined above.
The force between the two objects, which originates in the two objects, should only be a function of their separation and not of their absolute positions and ; otherwise, there would not be translational symmetry, and the laws of physics would have to change from place to place. The subtracted equation can therefore be written:
where is the reduced mass
Solving the equation for is the key to the two-body problem. The solution depends on the specific force between the bodies, which is defined by . For the case where follows an inverse-square law, see the Kepler problem.
Once and have been determined, the original trajectories may be obtained
as may be verified by substituting the definitions of R and r into the right-hand sides of these two equations.
## Two-body motion is planar
The motion of two bodies with respect to each other always lies in a plane (in the center of mass frame).
Proof: Defining the linear momentum and the angular momentum of the system, with respect to the center of mass, by the equations
where is the reduced mass and is the relative position (with these written taking the center of mass as the origin, and thus both parallel to ) the rate of change of the angular momentum equals the net torque
and using the property of the vector cross product that for any vectors and pointing in the same direction,
with .
Introducing the assumption (true of most physical forces, as they obey Newton's strong third law of motion) that the force between two particles acts along the line between their positions, it follows that and the angular momentum vector is constant (conserved). Therefore, the displacement vector and its velocity are always in the plane perpendicular to the constant vector .
## Energy of the two-body system
If the force is conservative then the system has a potential energy , so the total energy can be written as
In the center of mass frame the kinetic energy is the lowest and the total energy becomes
The coordinates and can be expressed as
and in a similar way the energy E is related to the energies and that separately contain the kinetic energy of each body:
## Central forces
For many physical problems, the force is a central force, i.e., it is of the form
where and is the corresponding unit vector. We now have:
where is negative in the case of an attractive force.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Two-body_problem&oldid=1346666556
