---
title: Accelerated Graphics Port
category: Macintosh internals
summary: Accelerated Graphics Port ( AGP ) is an obsolete parallel expansion card standard, designed by Intel independently of the PCI-SIG for attaching a video card to a computer system to assist in the acceleration of 3D computer graphics.
tags: macintosh internals, ibm pc compatibles, intel graphics, accelerated, graphics
---

Accelerated Graphics Port ( AGP ) is an obsolete parallel expansion card standard, designed by Intel independently of the PCI-SIG for attaching a video card to a computer system to assist in the acceleration of 3D computer graphics. It was originally designed as a generally compatible successor to PCI-type connections for video cards. The AGP slot was separate from the PCI bus, so that the graphics card as the top consumer of bandwidth in a computer system would not have to compete for bandwidth with other devices, while the overall throughput of the system was greatly increased by the addition of another data connection. The separation also allowed for improvements that broke compatibility with the myriad of existing PCI cards and AGP was not required to be a lowest common denominator standard. The introduction of more efficient queued transactions on top of PCI made it possible for the graphics card to use system memory directly in many circumstances where regular PCI cards required local copies of the data. Since 2004, AGP and PCI were progressively phased out in favor of PCI Express (PCIe). By mid-2008, PCI Express cards dominated the market and only a few AGP models were available, with GPU manufacturers and add-in board partners eventually dropping support for the interface relatively quickly in favor of PCI Express. The analogue of AGP in ISA bus systems was the VESA Local Bus.
## Advantages over PCI
AGP is a superset of the PCI standard, designed to overcome PCI's limitations in serving the requirements of the era's high-performance graphics cards.
The primary advantage of AGP is its independence from the PCI bus, providing a dedicated, point-to-point pathway between the expansion slot(s) and the motherboard chipset. The direct connection also allows backward-incompatible changes such as a lower signal voltage, which in turn allows a higher clock speed.
The second major change is the use of split transactions, wherein the address and data phases (request and response phases) are separated. More than one transaction can be in-flight. This allows READ transactions to perform equally well to WRITE transactions, which is hard to achieve with just strictly serial transaction processing where the bus must remain idle (in a wait state) while waiting for the read data access to finish (on the other hand, with or without queues, a "fire and forget" write transaction can be complete when it is received and before the actual memory write completes). With AGP's queued transactions, the bandwidth realized can be close to the theoretical maximum bandwidth. AGP has a high priority queue and a low priority queue to allow for fine-grained optimization. This great improvement in memory read performance makes it practical for an AGP card to read textures directly from system RAM, while a PCI graphics card must copy it from system RAM to the card's video memory. System memory is made available using the graphics address remapping table (GART), which apportions main memory as needed for texture storage. The maximum amount of system memory available to AGP is defined as the AGP aperture . Thus a trade-off could be realized in which the newly gained bandwidth could be exchanged for a lower parts count (graphics cards with little or no onboard memory).
Third, AGP allows (mandatory only in AGP 3.0) sideband addressing , meaning that the address and data buses are separated, so the address phase does not use the main address/data (AD) lines at all. This is done by adding an extra 8-bit "SideBand Address" bus, over which the graphics controller can issue new AGP requests while other AGP data is flowing over the main 32 address/data (AD) lines. This results in improved overall AGP data throughput.
Finally, PCI bus handshaking is simplified. Unlike PCI bus transactions, whose length is negotiated on a cycle-by-cycle basis using the FRAME# and STOP# signals, AGP transfers are always a multiple of 8 bytes long, with the total length included in the request. Further, rather than using the IRDY# and TRDY# signals for each word, data is transferred in blocks of 4 clock cycles (32 words at AGP 8× speed), and pauses are allowed only between blocks.
## History
The AGP slot first appeared on x86-compatible system boards based on Socket 7 Intel P5 Pentium and Slot 1 P6 Pentium II processors. Intel introduced AGP support with the i440LX Slot 1 chipset on August 26, 1997, and a flood of products followed from all the major system board vendors. AGP was developed by Intel independently of the PCI Special Interest Group, which neither reviewed nor endorsed it. Intel never released an AGP-equipped Socket 7 chipset.
Early video chipsets featuring AGP support included the Rendition Vérité V2200, 3dfx Voodoo Banshee, Nvidia RIVA 128, 3Dlabs PERMEDIA 2, Intel i740, ATI Rage series, Matrox Millennium II, and S3 ViRGE GX/2. Some early AGP boards used graphics processors built around PCI and were simply bridged to AGP. This resulted in the cards benefiting little from the new bus, with the only improvement used being the 66 MHz bus clock, with its resulting doubled bandwidth over PCI, and bus exclusivity. Intel's i740 was explicitly designed to exploit the new AGP feature set; in fact it was designed to texture only from AGP memory, making PCI versions of the board difficult to implement (local board RAM had to emulate AGP memory), though this was eventually accomplished much later in the form of AGP-to-PCI bridge-chips.
Microsoft first introduced AGP support into Windows via the USB Supplement patch for OSR2 of Windows 95, also known as OSR2.1, as well as Windows NT 4.0 with Service Pack 3, both in 1997. Linux support for AGP-enhanced fast data transfers was first added in 1999 with the implementation of the AGPgart kernel module.
## Later use
With the increasing adoption of PCIe, graphics cards manufacturers continued to produce AGP cards as the standard became obsolete. As GPUs began to be designed to connect to PCIe, an additional PCIe-to-AGP bridge-chip was required to create an AGP-compatible graphics card. The inclusion of a bridge, and the need for a separate AGP card design, incurred additional board costs.
The GeForce 6600 and ATI Radeon X800 XL, released during 2004–2005, were the first bridged cards. In 2009 AGP cards from Nvidia had a ceiling of the GeForce 7 series. In 2011 DirectX 10-capable AGP cards from AMD vendors (Club 3D, HIS, Sapphire, Jaton, Visiontek, Diamond, etc.) included the Radeon HD 2400, 3450, 3650, 3850, 4350, 4650, and 4670. The HD 5000 AGP series mentioned in the AMD Catalyst software was never available. There were many problems with the AMD Catalyst 11.2 - 11.6 AGP hotfix drivers under Windows 7 with the HD 4000 series AGP video cards; use of 10.12 or 11.1 AGP hotfix drivers is a possible workaround. Several of the vendors listed above make available past versions of the AGP drivers.
By 2010, no new motherboard chipsets supported AGP and few new motherboards had AGP slots, however some continued to be produced with older AGP-supporting chipsets.
In 2016, Windows 10 version 1607 dropped support for AGP. Possible future removal of support for AGP from open-source Linux kernel drivers was considered in 2020.
## Versions
Intel released "AGP specification 1.0" in 1997.
## 64-bit AGP
A 64-bit channel was once proposed as an optional standard for AGP 3.0 in draft documents, but it was dropped in the final version of the standard.
The standard allows 64-bit transfer for AGP8× reads, writes, and fast writes; 32-bit transfer for PCI operations.
## Unofficial variations
A number of non-standard variations of the AGP interface have been produced by manufacturers.
## Internal AGP interface
- Ultra-AGP, Ultra-AGPII: It is an internal AGP interface standard used by SiS for the north bridge controllers with integrated graphics. The original version supports same bandwidth as AGP 8×, while Ultra-AGPII has maximum 3.2 GB/s bandwidth.
## PCI-based AGP slots
- AGP Express: Not a true AGP interface, but allows an AGP card to be connected over the legacy PCI bus on a PCI Express motherboard. It is a technology used on motherboards made by ECS, intended to allow an existing AGP card to be used in a new motherboard instead of requiring a PCIe card to be obtained (since the introduction of PCIe graphics cards few motherboards provide AGP slots). An "AGP Express" slot is basically a PCI slot (with twice the electrical power) with an AGP connector. It offers backward compatibility with AGP cards, but provides incomplete support (some AGP cards do not work with AGP Express) and reduced performance—the card is forced to use the shared PCI bus at its lower bandwidth, rather than having exclusive use of the faster AGP.
- AGI: The ASRock Graphics Interface (AGI) is a proprietary variant of the Accelerated Graphics Port (AGP) standard. Its purpose is to provide AGP-support for ASRock motherboards that use chipsets lacking native AGP support. However, it is not fully compatible with AGP, and several video card chipsets are known not to be supported.
- AGX: The EPoX Advanced Graphics eXtended (AGX) is another proprietary AGP variant with the same advantages and disadvantages as AGI. User manuals recommend not using AGP 8× ATI cards with AGX slots.
- XGP: The Biostar Xtreme Graphics Port is another AGP variant, also with the same advantages and disadvantages as AGI and AGX.
## PCIe-based AGP slots
- AGR: The Advanced Graphics Riser is a variation of the AGP port used in some PCIe motherboards made by MSI to offer limited backward compatibility with AGP. It is, effectively, a modified PCIe slot allowing for performance comparable to an AGP 4×/8× slot, but does not support all AGP cards; the manufacturer published a list of some cards and chipsets that work with the modified slot.
## Compatibility
AGP cards are backward and forward compatible within limits. 1.5 V-only keyed cards will not go into 3.3 V slots and vice versa, though "Universal" cards exist which will fit into either type of slot. There are also unkeyed "Universal" slots that will accept either type of card. When an AGP Universal card is plugged-into an AGP Universal slot, only the 1.5 V portion of the card is used. Some cards, like Nvidia's GeForce 6 series (except the 6200) or ATI's Radeon X800 series, only have keys for 1.5 V to prevent them from being installed in older mainboards without 1.5 V support. Some of the last modern cards with 3.3 V support were:
- the Nvidia GeForce FX series (FX 5200, FX 5500, FX 5600, FX 5700, some FX 5800, FX 5900 and some FX 5950),
- certain Nvidia GeForce 6 series and 7 series (some 6600, 6800, 7300, 7600, 7800, 7900 and 7950 cards, really uncommon compared to their AGP 1.5v only versions; the GeForce 6200 is the only exception, as it was the most common card with 3.3 V support),
- the ATI Radeon 9000 series (Radeon 9500/9700/9800 (R300/R350), but not 9600/9800 (R360/RV360)).
Some cards incorrectly have dual notches, and some motherboards incorrectly have fully open slots, allowing a card to be plugged into a slot that does not support the correct signaling voltage, which may damage card or motherboard. Some incorrectly designed older 3.3 V cards have the 1.5 V key.
AGP Pro cards will not fit into standard slots, but standard AGP cards will work in a Pro slot. Motherboards equipped with a Universal AGP Pro slot will accept a 1.5 V or 3.3 V card in either the AGP Pro or standard AGP configuration, a Universal AGP card, or a Universal AGP Pro card.
There are some proprietary systems incompatible with standard AGP; for example, Apple Power Macintosh computers with the Apple Display Connector (ADC) have an extra connector which delivers power to the attached display. Some cards designed to work with a specific CPU architecture (e.g., PC, Apple) may not work with others due to firmware issues.
Mark Allen of Playtools.com has made the following comments regarding practical AGP compatibility for AGP 3.0 and AGP 2.0:
## Power consumption
Actual power supplied by an AGP slot depends upon the card used. The maximum current drawn from the various rails is given in the specifications for the various versions. For example, if maximum current is drawn from all supplies and all voltages are at their specified upper limits,
! Pin !! Side B !!colspan=2| Side A !! Comments
! 1
! 2
! 3
! 4
! 5
! 6
! 7
! 8
! 9
! 10
! 11
! 12
! 13
! 14
! 15
! 16
! 17
! 18
! 19
! 20
! 21
! 22
! 23
! 24
! 25
! 26
! 27
! 28
! 29
! 30
! 31
! 32
! 33
! 34
! 35
! 36
! 37
! 38
! 39
! 40
! 41
! 42
! 43
! 44
! 45
! 46
! 47
! 48
! 49
! 50
! 51
! 52
! 53
! 54
! 55
! 56
! 57
! 58
! 59
! 60
! 61
! 62
! 63
! 64
! 65
! 66
PCI signals omitted are:
- The −12 V supply
- The third and fourth interrupt requests (INTC#, INTD#)
- The JTAG pins (TRST#, TCK, TMS, TDI, TDO)
- The SMBus pins (SMBCLK, SMBDAT)
- The IDSEL pin; an AGP card connects AD to IDSEL internally
- The 64-bit extension (REQ64#, ACK64#) and 66 MHz (M66EN) pins
- The LOCK# pin for locked transaction support
Signals added are:
- Data strobes AD_STB[1:0] (and AD_STB[1:0]# in AGP 2.0)
- The sideband address bus SBA[7:0] and SB_STB (and SB_STB# in AGP 2.0)
- The ST[2:0] status signals
- USB+ and USB− (and OVERCNT# in AGP 2.0)
- The PIPE# signal (removed in AGP 3.0 for 0.8 V signaling)
- The RBF# signal
- The TYPEDET#, Vregcg and Vreggc pins (AGP 2.0 for 1.5V signaling)
- The DBI_HI and DBI_LO signals (AGP 3.0 for 0.8 V signaling only)
- The GC_DET# and MB_DET# pins (AGP 3.0 for 0.8V signaling)
- The WBF# signal (AGP 3.0 fast write extension)

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/wiki/Accelerated_Graphics_Port
