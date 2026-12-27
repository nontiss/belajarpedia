---
title: Two-port network
category: Two-port networks
summary: In electronics, a two-port network (a kind of four-terminal network or quadripole ) is an electrical network (i.e. a circuit) or device with two pairs of terminals to connect to external circuits.
tags: two-port networks, transfer functions, network
---

In electronics, a two-port network (a kind of four-terminal network or quadripole ) is an electrical network (i.e. a circuit) or device with two pairs of terminals to connect to external circuits. Two terminals constitute a port if the currents applied to them satisfy the essential requirement known as the port condition: the current entering one terminal must equal the current emerging from the other terminal on the same port. The ports constitute interfaces where the network connects to other networks, the points where signals are applied or outputs are taken. In a two-port network, often port 1 is considered the input port and port 2 is considered the output port.
It is commonly used in mathematical circuit analysis.
## Application
The two-port network model is used in mathematical circuit analysis techniques to isolate portions of larger circuits. A two-port network is regarded as a "black box" with its properties specified by a matrix of numbers. This allows the response of the network to signals applied to the ports to be calculated easily, without solving for all the internal voltages and currents in the network. It also allows similar circuits or devices to be compared easily. For example, transistors are often regarded as two-ports, characterized by their -parameters (see below) which are listed by the manufacturer. Any linear circuit with four terminals can be regarded as a two-port network provided that it does not contain an independent source and satisfies the port conditions.
Examples of circuits analyzed as two-ports are filters, matching networks, transmission lines, transformers, and small-signal models for transistors (such as the hybrid-pi model). The analysis of passive two-port networks is an outgrowth of reciprocity theorems first derived by Lorentz.
In two-port mathematical models, the network is described by a 2 by 2 square matrix of complex numbers. The common models that are used are referred to as - parameters , - parameters , - parameters , - parameters , and - parameters , each described individually below. These are all limited to linear networks since an underlying assumption of their derivation is that any given circuit condition is a linear superposition of various short-circuit and open circuit conditions. They are usually expressed in matrix notation, and they establish relations between the variables
- , voltage across port 1
- , current into port 1
- , voltage across port 2
- , current into port 2
which are shown in figure 1. The difference between the various models lies in which of these variables are regarded as the independent variables. These current and voltage variables are most useful at low-to-moderate frequencies. At high frequencies (e.g., microwave frequencies), the use of power and energy variables is more appropriate, and the two-port current–voltage approach is replaced by an approach based upon scattering parameters.
## General properties
There are certain properties of two-ports that frequently occur in practical networks and can be used to greatly simplify the analysis. These include:
- Reciprocal networks: A network is said to be reciprocal if the voltage appearing at port 2 due to a current applied at port 1 is the same as the voltage appearing at port 1 when the same current is applied to port 2. Exchanging voltage and current results in an equivalent definition of reciprocity. A network that consists entirely of linear passive components (that is, resistors, capacitors and inductors) is usually reciprocal, a notable exception being passive circulators and isolators that contain magnetized materials. In general, it will not be reciprocal if it contains active components such as generators or transistors.
- Symmetrical networks: A network is symmetrical if its input impedance is equal to its output impedance. Most often, but not necessarily, symmetrical networks are also physically symmetrical. Sometimes also antimetrical networks are of interest. These are networks where the input and output impedances are the duals of each other.
- Lossless network: A lossless network is one which contains no resistors or other dissipative elements.
## Impedance parameters ( z -parameters)
where
All the -parameters have dimensions of ohms.
For reciprocal networks . For symmetrical networks . For reciprocal lossless networks all the are purely imaginary.
## Example: bipolar current mirror with emitter degeneration
Figure 3 shows a bipolar current mirror with emitter resistors to increase its output resistance. Transistor is diode connected , which is to say its collector-base voltage is zero. Figure 4 shows the small-signal circuit equivalent to Figure 3. Transistor is represented by its emitter resistance :
a simplification made possible because the dependent current source in the hybrid-pi model for draws the same current as a resistor connected across . The second transistor is represented by its hybrid-pi model. Table 1 below shows the z-parameter expressions that make the z-equivalent circuit of Figure 2 electrically equivalent to the small-signal circuit of Figure 4.
The negative feedback introduced by resistors can be seen in these parameters. For example, when used as an active load in a differential amplifier, , making the output impedance of the mirror approximately
compared to only without feedback (that is with = 0 Ω). At the same time, the impedance on the reference side of the mirror is approximately
only a moderate value, but still larger than with no feedback. In the differential amplifier application, a large output resistance increases the difference-mode gain, a good thing, and a small mirror input resistance is desirable to avoid Miller effect.
## Admittance parameters ( y -parameters)
where
All the Y -parameters have dimensions of siemens.
For reciprocal networks . For symmetrical networks . For reciprocal lossless networks all the are purely imaginary. In 1954 a joint committee of the IRE and the AIEE adopted the term - parameters and recommended that these become the standard method of testing and characterising transistors because they were "peculiarly adaptable to the physical characteristics of transistors". In 1956, the recommendation became an issued standard; 56 IRE 28.S2. Following the merge of these two organisations as the IEEE, the standard became Std 218-1956 and was reaffirmed in 1980, but has now been withdrawn.
## Inverse hybrid parameters (g-parameters)
where
Often this circuit is selected when a voltage amplifier is wanted at the output. Off-diagonal g-parameters are dimensionless, while diagonal members have dimensions the reciprocal of one another. The resistors shown in the diagram can be general impedances instead.
## Example: common-base amplifier
Note: Tabulated formulas in Table 3 make the -equivalent circuit of the transistor from Figure 8 agree with its small-signal low-frequency hybrid-pi model in Figure 9. Notation: is base resistance of transistor, is output resistance, and is mutual transconductance. The negative sign for reflects the convention that are positive when directed into the two-port. A non-zero value for means the output current affects the input current, that is, this amplifier is bilateral . If , the amplifier is unilateral .
## ABCD -parameters
The -parameters are known variously as chain, cascade, or transmission parameters. There are a number of definitions given for parameters, the most common is,
Note: Some authors chose to reverse the indicated direction of I 2 and suppress the negative sign on I 2 .
where
For reciprocal networks . For symmetrical networks . For networks which are reciprocal and lossless, and are purely real while and are purely imaginary.
where
The negative sign of arises to make the output current of one cascaded stage (as it appears in the matrix) equal to the input current of the next. Without the minus sign the two currents would have opposite senses because the positive direction of current, by convention, is taken as the current entering the port. Consequently, the input voltage/current matrix vector can be directly replaced with the matrix equation of the preceding cascaded stage to form a combined matrix.
The terminology of representing the parameters as a matrix of elements designated etc. as adopted by some authors and the inverse parameters as a matrix of elements designated etc. is used here for both brevity and to avoid confusion with circuit elements.
## Table of transmission parameters
The table below lists and inverse parameters for some simple network elements.
## Scattering parameters (S-parameters)
The previous parameters are all defined in terms of voltages and currents at ports. -parameters are different, and are defined in terms of incident and reflected waves at ports. -parameters are used primarily at UHF and microwave frequencies where it becomes difficult to measure voltages and currents directly. On the other hand, incident and reflected power are easy to measure using directional couplers. The definition is,
where the are the incident waves and the are the reflected waves at port . It is conventional to define the and in terms of the square root of power. Consequently, there is a relationship with the wave voltages (see main article for details).
For reciprocal networks . For symmetrical networks . For antimetrical networks . For lossless reciprocal networks and
## Scattering transfer parameters ( T -parameters)
Scattering transfer parameters, like scattering parameters, are defined in terms of incident and reflected waves. The difference is that -parameters relate the waves at port 1 to the waves at port 2 whereas -parameters relate the reflected waves to the incident waves. In this respect -parameters fill the same role as parameters and allow the -parameters of cascaded networks to be calculated by matrix multiplication of the component networks. -parameters, like parameters, can also be called transmission parameters. The definition is,
- parameters are not as easy to measure directly as -parameters. However, -parameters are easily converted to -parameters, see main article for details.
## Combinations of two-port networks
When two or more two-port networks are connected, the two-port parameters of the combined network can be found by performing matrix algebra on the matrices of parameters for the component two-ports. The matrix operation can be made particularly simple with an appropriate choice of two-port parameters to match the form of connection of the two-ports. For instance, the -parameters are best for series connected ports.
The combination rules need to be applied with care. Some connections (when dissimilar potentials are joined) result in the port condition being invalidated and the combination rule will no longer apply. A Brune test can be used to check the permissibility of the combination. This difficulty can be overcome by placing 1:1 ideal transformers on the outputs of the problem two-ports. This does not change the parameters of the two-ports, but does ensure that they will continue to meet the port condition when interconnected. An example of this problem is shown for series-series connections in figures 11 and 12 below.
## Series-series connection
When two-ports are connected in a series-series configuration as shown in figure 10, the best choice of two-port parameter is the -parameters. The -parameters of the combined network are found by matrix addition of the two individual -parameter matrices.
As mentioned above, there are some networks which will not yield directly to this analysis.
## Series-parallel connection
When two-ports are connected in a series-parallel configuration as shown in figure 14, the best choice of two-port parameter is the -parameters. The -parameters of the combined network are found by matrix addition of the two individual -parameter matrices.
## Parallel-series connection
When two-ports are connected in a parallel-series configuration as shown in figure 15, the best choice of two-port parameter is the -parameters. The -parameters of the combined network are found by matrix addition of the two individual -parameter matrices.
## Cascade connection
When two-ports are connected with the output port of the first connected to the input port of the second (a cascade connection) as shown in figure 16, the best choice of two-port parameter is the -parameters. The -parameters of the combined network are found by matrix multiplication of the two individual -parameter matrices.
A chain of two-ports may be combined by matrix multiplication of the matrices. To combine a cascade of -parameter matrices, they are again multiplied, but the multiplication must be carried out in reverse order, so that;
## Example
Suppose we have a two-port network consisting of a series resistor followed by a shunt capacitor . We can model the entire network as a cascade of two simpler networks:
The transmission matrix for the entire network is simply the matrix multiplication of the transmission matrices for the two network elements:
Thus:
## Interrelation of parameters
Where is the determinant of .
Certain pairs of matrices have a particularly simple relationship. The admittance parameters are the matrix inverse of the impedance parameters, the inverse hybrid parameters are the matrix inverse of the hybrid parameters, and the form of the -parameters is the matrix inverse of the form. That is,
## Networks with more than two ports
While two port networks are very common (e.g., amplifiers and filters), other electrical networks such as directional couplers and circulators have more than 2 ports. The following representations are also applicable to networks with an arbitrary number of ports:
- Admittance ( ) parameters
- Impedance ( ) parameters
- Scattering ( ) parameters
For example, three-port impedance parameters result in the following relationship:
However the following representations are necessarily limited to two-port devices:
- Hybrid ( ) parameters
- Inverse hybrid ( ) parameters
- Transmission ( ) parameters
- Scattering transfer ( ) parameters
## Collapsing a two-port to a one port
A two-port network has four variables with two of them being independent. If one of the ports is terminated by a load with no independent sources, then the load enforces a relationship between the voltage and current of that port. A degree of freedom is lost. The circuit now has only one independent parameter. The two-port becomes a one-port impedance to the remaining independent variable.
For example, consider impedance parameters
Connecting a load, onto port 2 effectively adds the constraint
The negative sign is because the positive direction for is directed into the two-port instead of into the load. The augmented equations become
The second equation can be easily solved for as a function of and that expression can replace in the first equation leaving ( and and ) as functions of
So, in effect, sees an input impedance and the two-port's effect on the input circuit has been effectively collapsed down to a one-port; i.e., a simple two terminal impedance.
## h-parameters history
- D. A. Alsberg, "Transistor metrology", IRE Convention Record , part 9, pp. 39–44, 1953.
- also published as "Transistor metrology", Transactions of the IRE Professional Group on Electron Devices , vol. ED-1, iss. 3, pp. 12–17, August 1954.
- AIEE-IRE joint committee, "Proposed methods of testing transistors", Transactions of the American Institute of Electrical Engineers: Communications and Electronics , pp. 725–740, January 1955.
- "IRE Standards on solid-state devices: methods of testing transistors, 1956", Proceedings of the IRE , vol. 44, iss. 11, pp. 1542–1561, November, 1956.
- IEEE Standard Methods of Testing Transistors , IEEE Std 218-1956.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Two-port_network&oldid=1378923140
