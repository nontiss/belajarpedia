---
title: Train communication network
category: Rail technologies
summary: A train communication network (TCN) refers to a specific implementation for how equipment installed on a train communicates with other equipment installed on the same train. It is defined in international standard IEC 61375.
tags: rail technologies, serial buses, automated track-bound traffic, train, communication
---

A train communication network (TCN) refers to a specific implementation for how equipment installed on a train communicates with other equipment installed on the same train. It is defined in international standard IEC 61375. This specific standard uses two fieldbus networks. It consists of the Multifunction Vehicle Bus (MVB) inside each vehicle and of the Wire Train Bus (WTB) to connect the different vehicles.
## Multifunction vehicle bus (MVB)
The MVB connects individual nodes within a vehicle or closed train set. Unlike the WTB, there is no single connector standard for the MVB – instead, there are 3 defined media and connector classes:
- OGF (Optical Glass Fibre) uses 240-micron (6/635-in) fiber up to
- EMD (Electrical Medium Distance) uses shielded twisted pair with RS-485 transmitters and transformers for galvanic isolation, up to 200 m
- ESD (Electrical Short Distance) uses simple backplane wiring without galvanic isolation, up to 20 m
The plugs and sockets are the same as used by Profibus, with 2 x DE-9 sockets per device.
## History
MVB was derived from the P215 bus developed by Brown Boveri Cie (now ABB) in Switzerland, incorporating the publisher/subscriber principle from early field busses (DATRAS) . Back in 1984, IEC TC 57 defined the requirement specifications for busses to be used in electrical substation in collaboration with IEC SC65C. MVB presents many similarities with the FIP field bus (originally from , relabeled as Factory Instrumentation Protocol or some references also use the hybrid "Flux Information Protocol") that was developed in the French NFC 46602 standard series. Since both stemmed from the same IEC TC 57 specifications. This explains why MVB and FIP have similar operation (cyclic and event-driven), only the arbitration method in case of multiple access differs, as MVB used a binary bisection mode relying of collision detection while FIP piggy-backed a "look-at-me" bit over periodic data. Efforts to merge FIP and MVB failed at the stubbornness of the two parties . MVB, Profibus and WorldFIP were proposed as a substation bus in IEC TC 57, but to avoid parallel solutions, IEC TC 57 decided that none will be used and favored Ethernet as a common denominator .
The MVB frames are not compatible with IEC 61158-2 fieldbus frames as it omits most of the preamble synchronization (which is not required if zero-crossing detection is possible).
MVB is similar to FlexRay, both have the "process data", which is called "static segment" in FlexRay, and "message data", which is the "dynamic segment" and are driven by a fixed TDMA scheme. Running FlexRay with 2.5 Mbit, an RS-485 physical layer and only one "coldstarter" would lead to a very similar behavior in respect to the application. Despite the similarities, no rail-manufacturer has considered FlexRay, since they valuated a common solution higher than a multitude of better busses. Conversely, in 1999, the automotive industry evaluated MVB (in an extended 24 Mbit/s version), but dropped it because of the costs, which should be unreasonably low for the mass-market of millions of vehicles.
## Wire train bus (WTB)
The wire train bus has been designed for international passenger trains with variable composition, consisting of up to 22 vehicles.
The medium consists of a duplicated shielded twisted pair cable, which runs in the UIC cables between the vehicles.
The connector between the vehicles is the 18-pole UIC connector. Since connectors are exposed and can oxidize, a current pulse is applied at connection establishment to evaporate the oxide layer, called fritting . The standard connector for the WTB nodes is a 9-pin DIN connector.
The physical level uses RS-485 levels at 1 Mbit/s data rate. The encoding uses a Manchester II code and a HDLC frame protocol with proper voltage balancing to avoid DC components in the galvanic isolation transformers. The Manchester decoder uses a phase/quadrature demodulation (not RS-485, that operates with zero-crossings) which allows to span under worst-case conditions, especially when only the two extremity vehicles are equipped, as is the case with multiple traction for freight trains. No repeaters are foreseen since vehicles in between can have discharged batteries.
A unique property of the WTB is the train inauguration ( Zugtaufe in German) in which the newly connected vehicles receive an address in sequence and can identify the vehicle side (called port and starboard like in the marine) so that doors open on the correct side. Up to 32 addresses can be dynamically allocated. When two train compositions join, the addresses are reallocated to form a new composition of vehicles with a sequential address. Vehicles without WTB node ("c onduction vehicles ") are not counted.
The frames have a maximum payload of 1024 bits.
The WTB operates cyclically to provide deterministic operation, with a period of 25 ms, used mainly for the traction control . The WTB also supports sporadic data transmission for diagnostics. The content of the periodic and sporadic frames is governed by the UIC 556 standard. Since frame size is limited, a version of TCP with reduced overhead was used for message segmenting and reassembly, that at the same time allows to cope with changes in composition, called RTP (Real-Time Protocol).
## Alternate train buses
## History
The WTB was derived from the German developed by ABB Henschel (now Bombardier ). It benefited from the phase/quadrature decoding provided by Italy and from an improved train inauguration provided by Switzerland, based on the experience with the FSK multiple traction bus of ABB Secheron, Geneva used in the SBB freight trains . The physical layer of WTB shows similarities with the WorldFIP field bus (EN 50170 part 4) - its "voltage mode" did use 1 Mbit/s and a maximum of 32 stations on the bus with a maximum length of , the use of transceivers for FIP was studied early in the TCN evaluation, but the Phase/Quadrature decoding was used instead.
## Usage
The TCN is used in most of the modern train control systems usually connecting the vehicles with an 18-pin UIC 558, including:
- Deutsche Bahn: ICE T, ICE-TD, ICE 3 and TRAXX AC2 P160
- Swiss Federal Railways: IC2000 and
- Austrian Federal Railways: All Railjet and Talent trains
## IEC 61375 standards
IEC 61375 is a suite of standards.
## Notes and references

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Train_communication_network&oldid=1380358622
