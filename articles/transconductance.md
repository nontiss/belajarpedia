---
title: Transconductance
category: Transfer functions
summary: Transconductance (for transfer conductance ), also infrequently called mutual conductance , is the electrical characteristic relating the current through the output of a device to the voltage across the input of a device.
tags: transfer functions, electrical resistance and conductance, transconductance
---

Transconductance (for transfer conductance ), also infrequently called mutual conductance , is the electrical characteristic relating the current through the output of a device to the voltage across the input of a device. Conductance is the reciprocal of resistance.
Transadmittance (or transfer admittance ) is the AC equivalent of transconductance.
## Definition
Transconductance is very often denoted as a conductance, , with a subscript, , for mutual . It is defined as follows:
For small signal alternating current, the definition is simpler:
The SI unit for transconductance is the siemens , with the symbol S , as in conductance.
## Transresistance
Transresistance (for transfer resistance ), also infrequently referred to as mutual resistance , is the dual of transconductance. It refers to the ratio between a change of the voltage at two output points and a related change of current through two input points, and is denotated as :
The SI unit for transresistance is simply the ohm, as in resistance.
Transimpedance (or, transfer impedance ) is the AC equivalent of transresistance, and is the dual of transadmittance.
## Devices
## Vacuum tubes
For vacuum tubes, transconductance is defined as the change in the plate (anode) current divided by the corresponding change in the grid/cathode voltage, with a constant plate (anode) to cathode voltage. Typical values of for a small-signal vacuum tube are 1 to . It is one of the three characteristic constants of a vacuum tube, the other two being its gain (mu) and plate resistance or . The Van der Bijl equation defines their relation as follows:
## Field-effect transistors
Similarly, in field-effect transistors, and MOSFETs in particular, transconductance is the change in the drain current divided by the small change in the gate–source voltage with a constant drain–source voltage. Typical values of for a small-signal field-effect transistor are .
Using the Shichman–Hodges model, the transconductance for the MOSFET can be expressed as (see )
where is the DC drain current at the bias point, and is the overdrive voltage, which is the difference between the bias point gate–source voltage and the threshold voltage (i.e., ). The overdrive voltage (sometimes known as the effective voltage) is customarily chosen at about 70–200 mV for the 65 nm process node ( ) for a of 11–32 mS/μm.
Additionally, the transconductance for the junction FET is given by
where is the pinchoff voltage, and is the maximum drain current.
## Bipolar transistors
The of bipolar small-signal transistors varies widely, being proportional to the collector current. It has a typical range of . The input voltage change is applied between the base/emitter and the output is the change in collector current flowing between the collector/emitter with a constant collector/emitter voltage.
The transconductance for the bipolar transistor can be expressed as
where is the DC collector current at the Q-point, and is the thermal voltage, typically about at room temperature. For a typical current of , . The input impedance is the current gain ( ) divided by the transconductance.
The output (collector) conductance is determined by the Early voltage and is proportional to the collector current. For most transistors in linear operation it is well below .
## Amplifiers
## Transconductance amplifiers
A transconductance amplifier ( g amplifier) puts out a current proportional to its input voltage. In network analysis , the transconductance amplifier is defined as a ( ). These amplifiers are commonly seen installed in a cascode configuration, which improves the frequency response.
An ideal transconductance amplifier in a voltage follower configuration behaves at the output like a resistor of value , between a buffered copy of the input voltage and the output. If the follower is loaded by a single capacitor , the voltage follower transfer function has a single pole with time constant , or equivalently it behaves as a 1st-order low-pass filter with a bandwidth of .
## Operational transconductance amplifiers
An operational transconductance amplifier (OTA) is an integrated circuit which can function as a transconductance amplifier. These normally have an input to allow the transconductance to be controlled.
## Transresistance amplifiers
A transresistance amplifier outputs a voltage proportional to its input current. The transresistance amplifier is often referred to as a transimpedance amplifier , especially by semiconductor manufacturers.
The term for a transresistance amplifier in network analysis is current controlled voltage source ( CCVS ).
A basic inverting transresistance amplifier can be built from an operational amplifier and a single resistor. Simply connect the resistor between the output and the inverting input of the operational amplifier and connect the non-inverting input to ground. The output voltage will then be proportional to the input current at the inverting input, decreasing with increasing input current and vice versa.
Specialist chip transresistance (transimpedance) amplifiers are widely used for amplifying the signal current from photo diodes at the receiving end of ultra high speed fibre optic links.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Transconductance&oldid=1360519233
