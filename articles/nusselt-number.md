---
title: Nusselt number
category: Convection
summary: The Nusselt number is a nondimensionalization of the convective heat transfer coefficient.
tags: convection, dimensionless numbers of fluid mechanics, dimensionless numbers of thermodynamics, nusselt, number
---

The Nusselt number is a nondimensionalization of the convective heat transfer coefficient. Like the heat transfer coefficient, the Nusselt number may be defined locally, at a single position on a surface, or as an average value that represents the heat flow from the entire surface.
The Nusselt number is named in honor of Wilhelm Nusselt, who first identified this dimensionless group in 1915.
Analytical results and empirical correlations allow the Nusselt number to be estimated in many situations. For forced convection, these expressions depend on the Reynolds number and the Prandtl number. For natural convection (or "free" convection) the predictions use the Grashof number or Rayleigh number along with the Prandtl number.
The mass transfer analog of the Nusselt number is the Sherwood number.
## History
The group now known as the Nusselt number was first identified by Wilhelm Nusselt in a 1915 paper. In that paper, he also identified the groups that became the Grashof number, the Prandtl number, and the Reynolds number. Nusselt used these groups effectively to correlate data for natural convection and, in a 1917 paper, forced convection.
In 1931, the Association of German Engineers formally named the dimensionless group the Nusselt number . The term was quickly adopted internationally.
## Definition
The heat transfer coefficient, , at a surface cooled by a fluid is the ratio of the heat flux [W/m 2 ] from the surface to the temperature difference [K]
between the surface and the fluid far from the surface: [W/(m 2 ·K)]. The Nusselt number, , is formed by nondimensionalizing with a characteristic length [m] and the thermal conductivity of the fluid [W/(m·K)]:
The Nusselt number is a dimensionless group. The subscript, L , indicates which characteristic length is used.
## Selection of characteristic length
The characteristic length should be related to the thickness of the thermal boundary layer. In a tube, the thermal boundary layer will be limited by the tube diameter, , so that the diameter represents the scale of the boundary layer. On a flat plate, the length of the plate, , determines the average thickness of the boundary layer on the plate. On the other hand, the local thickness of the flat plate boundary layer, at a position , is determined by the value of , so that is the characteristic length for the local heat transfer coefficient on the plate.
Some additional examples of characteristic length are: the outer diameter of a cylinder in (external) crossflow (perpendicular to the cylinder axis), the height of a vertical plate undergoing natural convection, or the diameter of a sphere. For complex shapes, the length may be defined as the volume of the fluid body divided by the surface area.
## Local and average Nusselt numbers
At a location on a surface, the local heat transfer coefficient, , relates the local heat flux, , to the local temperature difference :
The local heat transfer coefficient varies along the surface of a body. It becomes lower as the thermal boundary layer becomes thicker. It increases suddenly where the boundary layer transitions from laminar to turbulent flow.
The local Nusselt number is a nondimensionalization of the local heat transfer coefficient, , at a position on a surface:
The average heat transfer coefficient relates the average temperature difference to the average heat flux over the body. For an isothermal body the temperature difference is constant, and if the body has length the average heat flux is
The average Nusselt number is then defined as
For a uniform flux surface, the temperature difference is not constant, and so the temperature difference must be averaged to find the average heat transfer coefficient:
The average temperature difference is another integral:
The average Nusselt number is defined just as for an isothermal surface:
The term "average Nusselt number" can cause confusion because the Nusselt number is not what has been averaged. For an isothermal surface, the heat flux has been averaged, while for a uniform flux surface, the temperature difference has been averaged.
## Stanton number
A closely related dimensionless group is the Stanton number used in some studies of forced convection:
where are the fluid density, specific heat capacity, and free stream speed.
## Confusion with the Biot number
A similar nondimensional group is the Biot number, which compares the thermal resistance of heat conduction in the body to the thermal resistance of convection outside the body. The Biot number uses the thermal conductivity of the solid body rather than the fluid. The Biot number should not be confused with the Nusselt number.
## Relationship of Nusselt number to laminar boundary layer thickness
An understanding of convection boundary layers is necessary to understand convective heat transfer between a surface and a fluid flowing past it. A thermal boundary layer develops if the fluid free stream temperature and the surface temperatures differ. A temperature profile is created by the energy exchange resulting from this temperature difference.
The local heat transfer rate can be written using Newton's law of cooling as
At the surface of the body, the fluid velocity is zero as a result of the no-slip condition, so heat transfer in the fluid at the surface is by conduction alone:
These two terms are equal; thus
For a laminar boundary layer (see figure), the temperature gradient at the surface has a temperature change over a distance proportional to the thermal boundary layer thickness, , so a crude approximation is:
Hence, the laminar Nusselt number is greater when the thermal boundary layer is thinner:
## Analytical results and empirical correlations for Nu
For forced convection, the Nusselt number is generally a function of the Reynolds number and the Prandtl number, or
For free, or natural, convection, the average Nusselt number is usually expressed as a function of the Rayleigh number or Grashof number and the Prandtl number:
or
since Ra = GrPr.
Analytical results and empirical correlations that express the Nusselt number in the aforementioned forms are available for a wide variety of geometries.
## Evaluation of physical properties
When calculating the Nusselt number, the thermal conductivity, the Prandtl number, and the properties in the Reynolds or Grashof numbers are usually evaluated at the film temperature. The film temperature is the average of the wall temperature and free stream or bulk temperature. When the bulk temperature changes significantly along the length of the tube, the average bulk temperature can be used.
## Free, or natural, convection
## Free convection at a vertical wall
Churchill and Chu correlated a wide range of data with the following expression, which includes both laminar and turbulent flow:
The transition from a laminar to a turbulent boundary occurs at . For laminar flows, Churchill and Chu recommended the following, slightly more accurate correlation:
## Free convection from horizontal plates
If the characteristic length is defined
where is the surface area of the plate and is its perimeter.
Then for the top surface of a hot object in a colder environment or bottom surface of a cold object in a hotter environment
And for the bottom surface of a hot object in a colder environment or top surface of a cold object in a hotter environment
## Free convection from enclosure heated from below
In 1959, Globe and Dropkin reported the following correlation for wide fluid layers between a lower heated and upper cooled plate:
This equation "holds when the horizontal layer is sufficiently wide so that the effect of the short vertical sides is minimal."
The result limits to for small Reynolds numbers, which corresponds to heat conduction into a sphere in an infinite medium.
## Forced convection in turbulent pipe flow
## Gnielinski correlation
Gnielinski's correlation (1975) for flow in smooth tubes is:
where is the Darcy friction factor that can either be obtained from the Moody chart or from the correlation of Filonenko:
The Gnielinski correlation is valid for:
This correlation is much more accurate than 1930s power-law correlations such as the Dittus–Boelter equation.
## Gnielinski's simplified correlations
Gnielinski also developed power-law correlations for limited ranges of Prandtl number, which agree very closely with his full-range correlation. These equations are simpler to use, while remaining accurate:
These equations apply for smooth tubes with .
## Dittus–Boelter equation
The Dittus–Boelter equation (for turbulent flow in smooth-walled tubes), as introduced by W.H. McAdams, is one of several power-law correlations that were published in the 1930s. These equations are based on smaller data sets than the Gnielinski correlations, represent smaller ranges of Reynolds and Prandtl number, and are generally less accurate. The Dittus–Boelter equation is:
where:
- is the inside diameter of the circular duct
- is the Prandtl number
- for the fluid being heated, and for the fluid being cooled.
The Dittus–Boelter equation is valid for
## Sieder–Tate correlation
The Sieder–Tate correlation for turbulent pipe flow (1936) takes account of the change in viscosity ( and ) due to temperature change between the average bulk temperature of the fluid and wall temperature. The Sieder–Tate correlation may need to be solved iteratively if the bulk or wall temperature is unknown.
where:
- is the fluid viscosity at the bulk fluid temperature
- is the fluid viscosity at tube wall
The Sieder–Tate correlation is valid for
Taking water with a bulk fluid average temperature of , viscosity and a heat transfer surface temperature of (viscosity , a viscosity correction factor for can be obtained as 1.45. This increases to 3.57 with a heat transfer surface temperature of (viscosity ), making a significant difference to the Nusselt number and the heat transfer coefficient.
## Forced convection in fully developed laminar flow in a tube
Solution of the governing equations for fully developed, laminar pipe flow leads to very simple results. The Nusselt numbers tend towards a constant value for long tubes:
where:
- D h = hydraulic diameter
- k = thermal conductivity of the fluid
- h = convective heat transfer coefficient
## Convection with uniform wall temperature for circular tubes
From Incropera & DeWitt,
OEIS sequence gives this value as .
## Convection with uniform wall heat flux for circular tubes
For the case of constant surface heat flux,

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/wiki/Nusselt_number
