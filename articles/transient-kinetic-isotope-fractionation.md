---
title: Transient kinetic isotope fractionation
category: Chemical kinetics
summary: Transient kinetic isotope effects (or fractionation ) occur when the reaction leading to isotope fractionation does not follow pure first-order kinetics (FOK) and therefore isotopic effects cannot be described with the classical equilibrium
tags: chemical kinetics, isotope separation, fractionation, transient, kinetic
---

Transient kinetic isotope effects (or fractionation ) occur when the reaction leading to isotope fractionation does not follow pure first-order kinetics (FOK) and therefore isotopic effects cannot be described with the classical equilibrium fractionation equations or with steady-state kinetic fractionation equations (also known as the Rayleigh equation). In these instances, the general equations for biochemical isotope kinetics ( GEBIK ) and the general equations for biochemical isotope fractionation ( GEBIF ) can be used.
The GEBIK and GEBIF equations are the most generalized approach to describe isotopic effects in any chemical, catalytic reaction and biochemical reactions because they can describe isotopic effects in equilibrium reactions, kinetic chemical reactions and kinetic biochemical reactions. In the latter two cases, they can describe both stationary and non-stationary fractionation (i.e., variable and inverse fractionation). In general, isotopic effects depend on the number of reactants and on the number of combinations resulting from the number of substitutions in all reactants and products. Describing with accuracy isotopic effects, however, depends also on the specific rate law used to describe the chemical or biochemical reaction that produces isotopic effects. Normally, regardless of whether a reaction is purely chemical or whether it involves some enzyme of biological nature, the equations used to describe isotopic effects base on FOK. This approach systematically leads to isotopic effects that can be described by means of the Rayleigh equation. In this case, isotopic effects will always be expressed as a constant, hence will not be able to describe isotopic effects in reactions where fractionation and enrichment are variable or inverse during the course of a reaction. Most chemical reactions do not follow FOK; neither biochemical reactions can normally be described with FOK. To properly describe isotopic effects in chemical or biochemical reactions, different approaches must be employed such as the use of Michaelis–Menten reaction order (for chemical reactions) or coupled Michaelis–Menten and Monod reaction orders (for biochemical reactions). However, conversely to Michaelis–Menten kinetics, GEBIK and GEBIF equations are solved under the hypothesis of non-steady state. This characteristic allows GEBIK and GEBIF to capture transient isotopic effects.
## Mathematical description of transient kinetic isotope effects
The GEBIK and GEBIF equations are introduced here below.
## Notation
The GEBIK and GEBIF equations describe the dynamics of the following state variables
- S : substrate concentration
- P : product concentration
- E : enzyme concentration
- C : complex concentration
- B : biomass concentration
Both S and P contain at least one isotopic expression of a tracer atom. For instance, if the carbon element is used as a tracer, both S and P contain at least one C atom, which may appear as ^{12}C and ^{13}C . The isotopic expression within a molecule is
where is the number of tracer atoms within S, while is the number of isotopic substitutions in the same molecule. The condition must be satisfied. For example, the N2 product in which 1 isotopic substitution occurs (e.g., ^{15}N^{14}N ) will be described by ^1_2P .
Substrates and products appear in a chemical reaction with specific stoichiometric coefficients. When chemical reactions comprise combinations of reactants and products with various isotopic expressions, the stoichiometric coefficients are functions of the isotope substitution number. If and are the stoichiometric coefficient for substrate and product, a reaction takes the form
For example, in the reaction {^{14}NO3^-} + ^{15}NO3^- -> {^{14}{N {^{15}{NO , the notation is {^0_1S} + {^1_1S} -> {^1_2P} with for both isotopologue reactants of the same substrate with substitution number and , and with for ^1_2P and because the reaction does not comprise production of ^0_2P = {^{14}N2O} and ^2_2P = {^{15}N2O} .
For isotopomers, the substitution location is taken into account as and , where and indicate a different expressions of the same isotopologue . Isotopomers only exist when and . The substitution location has to be specifically defined depending on the number of tracer atoms , number of substitutions , and molecule structure. For multiatomic molecules that are symmetric with respect to tracer position, there is no need to specify the substitution position when . For example, one substitution of deuterium D\ =\ {^2H} in the symmetric methane molecule CDH3 does not require the use of the right superscript. In the case that , the substitution location has to be specified, while for CHD3 and CD4 it is not required. For example, two H substitutions in CD2H2 can occur in adjacent or non-adjacent locations. Using this notation, the reaction {CD2H2} + {2O2} -> {H2O} + {D2O} + {CO2}, can be written as
- {^2_4S}^{\beta} -> {^0_2P} + {^2_2P}
where in {^2_4S}^{\beta} defines only one of the two methane forms (either with adjacent or non-adjacent D atoms). The location of D in the two isotopologue water molecules produced on the right-hand side of the reaction has not been indicated because D is present in only one water molecule at saturation, and because the water molecule is symmetric. For asymmetric and multiatomic molecules with and , definition of the substitution location is always required. For instance, the isotopomers of the (asymmetric) nitrous oxide molecule N2O are ^1_2S^\beta= {^{15}N}{^{14}NO} and ^1_2S^\gamma= {^{14}N}{^{15}NO} .
Reactions of asymmetric isotopomers can be written using the partitioning coefficient as
where . For example, using N isotope tracers, the isotopomer reactions
- {^{14}NO3^-} + {^{15}NO3^-} -> {^{14}N}{^{15}NO},
- {^{14}NO3^-} + {^{15}NO3^-} -> {^{15}N}{^{14}NO},
can be written as one reaction in which each isotopomer product is multiplied by its partition coefficient as
- {^0_1S} + {^1_1S} -> \mathit{u}_\beta {^1_2P}^\beta + \mathit{u}_\gamma {^1_2P}^\gamma,
with . More generally, the tracer element does not necessarily occur in only one substrate and one product. If substrates react releasing products, each having an isotopic expression of the tracer element, then the generalized reaction notation is
For instance, consider the ^{16}O and ^{18}O tracers in the reaction
- {CH2^{18}O}+{^{16}O2} -> {H2^{16}O} + C^{18}O^{16}O
In this case the reaction can be written as
- {^1_1S1} + {^0_2S2} -> {^0_1P1} + {^1_2P2}
with two substrates and two products without indication of the substitution location because all molecules are symmetric.
Biochemical kinetic reactions of type ( ) are often catalytic reactions in which one or more substrates, , bind to an enzyme, E, to form a reversible activated complex, C, which releases one or more
products, , and free, unchanged enzyme. These reactions belong to the type of reactions that can be described by Michaelis–Menten kinetics. Using this approach for substrate and product isotopologue and isotopomer expressions, and under the prescribed stoichiometric relationships among them, leads to the general reactions of the Michaelis–Menten type
with the index , where depends on the number of possible atomic combinations among all isotopologues and isotopomers. Here, , , and are the rate constants indexed for each of the m reactions.
## Example
The reactions
- 2 ^{14}NO3^- -> {^{14}N2O}
- {^{14}NO3^-} + {^{15}NO3^-} -> {^{14}N}{^{15}NO}
- {^{14}NO3^-} + {^{15}NO3^-} -> {^{15}N}{^{14}NO}
- 2 ^{15}NO3^- -> {^{15}N2O}
can be written as
- {2 ^0_1S} + {E} [{k}{1(1)}][{k}{2(1)}] {C1} ->[{k}_{3(1)}] {^0_2P} + {E}
- {^0_1S} + {^1_1S} + {E} [{k}{1(2)}][{k}{2(2)}] {C2} ->[{k}{3(2)}] \mathit{u}\beta {^1_2P}^\beta + \mathit{u}_\gamma{^1_2P}^\gamma + {E}
- {2 ^1_1S} + {E} [{k}{1(3)}][{k}{2(3)}] {C3} ->[{k}_{3(3)}] {^2_2P} + {E}
## Isotope mass balance
The following isotope mass balances must hold
## General equations for biochemical isotope kinetics (GEBIK)
To solve for the concentration of all components appearing in any general biochemical reaction as in ( ), the Michaelis–Menten kinetics for an enzymatic reaction are coupled with the Monod kinetics for biomass dynamics. The most general case is to assume that the enzyme concentration is proportional to the biomass concentration and that the reaction is not in quasi-steady state. These hypotheses lead to the following system of equations
with , and where is the concentration of the most limiting substrate in each reaction i , z is the enzyme yield coefficient, Y is the yield coefficient expressing the biomass gain per unit of released product and is the biomass mortality rate.
## General equations for biochemical isotope fractionation (GEBIF)
The isotopic composition of the components in a biochemical system can be defined in different ways depending on the definition of isotopic ratio. Three definitions are described here:
## Isotopic ratio – definition 1
Isotopic ratio relative to each component in the system, each with its isotopic expression, with respect to the concentration of its most abundant isotopologue
## Isotopic ratio – definition 2
Isotopic ratio relative to the mass of the tracer element in each component;
where, and are the molecular weight of each isotopic expression of the substrate and product.
## Isotopic ratio – definition 3
Isotopic ratio relative to the mass of the tracer element in the accumulated substrates and products
## Isotopic composition
Regardless of the definition of the isotopic ratio, the isotopic composition of substrate and product are expressed as
where is a standard isotopic ration. Here, definition 3 of isotopic ratio has been used, however, any of the three definitions of isotopic ratio can equally be used.
## Fractionation factor
The isotopic ratio of the product can be used to define the instantaneous isotopic ratio
and the time-dependent fractionation factor
## Isotopic enrichment
The time-dependent isotopic enrichment is simply defined as
## Simplified forms of GEBIK and GEBIF
Under specific assumptions, the GEBIK and GEBIF equations become equivalent to the equation for steady-state kinetic isotope fractionation in both chemical and biochemical reactions. Here two mathematical treatments are proposed: (i) under biomass-free and enzyme-invariant (BFEI) hypothesis and (ii) under quasi-steady-state (QSS) hypothesis.
## BFEI hypothesis
In instances where the biomass and enzyme concentrations are not appreciably changing in time, we can assume that biomass dynamics is negligible and that the total enzyme concentration is constant, and the GEBIK equations become
Eqs. ( ) for isotopic compositions, Eq. ( ) for the fractionation factor and Eq. ( ) for the enrichment factor equally applies to the GEBIK equations under the BFEI hypothesis.
## QSS hypothesis
If the quasi-steady-state hypothesis is assumed in addition to BFEI hypothesis, then the complex concentration can be assumed to be in a stationary (steady) state according to the Briggs–Haldane hypothesis, and the GEBIK equations become
which are written in a form similar to the classical Micaelis-Menten equations for any substrate and product. Here, the equations also show that the various isotopologue and isotopomer substrates appear as competing species. Eqs. ( ) for isotopic compositions, Eq. ( ) for the fractionation factor and Eq. ( ) for the enrichment factor equally applies to the GEBIK equations under the BFEI and QSS hypothesis.
## Example of application of GEBIK and GEBIF
An example is shown where GEBIK and GEBIF equations are used to describe the isotopic reactions of N2O consumption into N2 according to the simultaneous set of reactions
- ^{14}N2O -> {^{14}N2},
- {^{14}N}{^{15}NO} -> {^{14}N}{^{15}N},
- {^{15}N}{^{14}NO} -> {^{14}N}{^{15}N},
These can be rewritten using the notation introduced before as.
- {^0_2S} + {E} [{k}{2(1)}][{k}{1(1)}] C1 ->[{k}_{3(1)}] {^0_2P} + {E},
- {^1_2S}^\beta + {E} [{k}{2(2)}][{k}{1(2)}] C2 ->[{k}_{3(2)}] {^1_2P} + {E},
- {^1_2S}^\gamma + {E} [{k}{2(3)}][{k}{1(3)}] C3 ->[{k}_{3(3)}] {^1_2P} + {E},
The substrate ^2_2S\ =\ {^{15}N2O} has not been included due to its scarcity. In addition, we have not specified the isotopic substitution in the N2 product of the second and third reactions because N2 is symmetric. Assuming that the second and third reactions have identical reaction rates , , and , the full GEBIK and GEBIF equations are
## Example of application of GEBIK and GEBIF under BFEI and QSS hypotheses
The same reaction can be described with the GEBIK and GEBIF equations under the BFEI and QSS approximations as
where K3 has been substituted with K2 because the rate constants in the third reaction have been assumed to equal those of the second reaction.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Transient_kinetic_isotope_fractionation&oldid=1352660907
