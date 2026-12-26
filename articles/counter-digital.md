---
title: Counter (digital)
category: Numeral systems
summary: In digital electronics, a counter is a sequential logic circuit that counts and stores the number of positive or negative transitions of a clock signal.
tags: numeral systems, digital circuits, unary operations, counter, digital
---

In digital electronics, a counter is a sequential logic circuit that counts and stores the number of positive or negative transitions of a clock signal. with a clock input signal and multiple output signals that collectively represent the state. The state indicates the current count, encoded directly as a binary or binary-coded decimal (BCD) number or using encodings such as one-hot or Gray code. Most counters have a reset input which is used to initialize the count. Depending on the design, a counter may have additional inputs to control functions such as count enabling and parallel data loading.
Digital counters are categorized in various ways, including by attributes such as modulus and output encoding, and by supplemental capabilities such as data preloading and bidirectional (up and down) counting. Every counter is classified as either synchronous or asynchronous. Some counters, specifically ring counters and Johnson counters, are categorized according to their unique architectures.
Counters are the most commonly used sequential circuits ).
- Reset (input) – sets count to zero. Some IC manufacturers name this signal "clear" or "master reset (MR)". Depending on the counter design, this signal may be asynchronous or synchronous.
- Count (output) - bit vector representing the accumulated count. Depending on the counter design, this may be the current state (flip-flop outputs) or an encoding of the current state.
In addition to Clock and Reset, many counters provide other input signals such as:
- Enable – allows or inhibits counting. Sometimes this is labeled CE (count enable).
- Direction – determines whether count will increment or decrement.
- Data – parallel input data which represents a particular count value.
- Load – copies parallel input data to the counter. This typically takes precedence over Enable if both Load and Enable are asserted.
The maximum possible modulus of a counter is determined by the number of flip-flops. More specifically, a counter with n flip-flops has a maximum possible modulus of .
Since every flip-flop introduces a delay from active clock edge to output toggle, the counter bits change state at different times, producing a ripple effect that causes the count to be unstable while the input clock propagates through the flip-flops. During this instablility, the count will briefly transition through one or more invalid values. The duration of this instability (the settling time) depends on several factors, including the clock-to-output delay for each flip-flop and, for any particular count transition, the number of bits that change state. The maximum settling time occurs when all counter bits change state (i.e., when the counter overflows or underflows) and thus is proportional to the number of flip-flops.
This makes ripple counters unsuitable for use in synchronous circuits that require the counter to have a fast output settling time. Also, it is often impractical to use ripple counter output bits as clocks for external circuits because the ripple effect causes timing skew between the bits. Ripple counters are commonly used as general-purpose counters and clock frequency dividers in applications where instantaneous count and timing skew are unimportant. Asynchronous counters are typically not used in VLSI ICs due to the difficulties of simulating and testing them and because they require much greater design effort to ensure reliable operation. and all bits are initialized to zero, thus producing a Gray code output sequence. It can be clocked at relatively high frequencies because there are no intermediate logic gates, and consequently the worst-case propagation delay is from clock to flip-flop output. A Johnson counter is MOD-2n, where n is the number of flip-flops. For example, the Johnson counter shown below has four flip-flops and therefore is a MOD-8 counter.
Johnson counters are commonly used as state machine sequencers, as prescalers in high frequency counting applications, and in specialized applications such as analog waveform generation (e.g., Davies sinusoidal generator).
## State machine attributes
## State register
A digital counter is a finite state machine in which the counter's flip-flops serve as the state register. The value stored in the state register is a bit vector comprising the counter's current state.
## State sequencing
When not otherwise influenced by its input signals, a counter will cyclically step through a fixed sequence of states. This makes counters a natural fit for Moore machines, which in turn simplifies the design and promotes reliable operation.
More specifically, counters are most commonly implemented as Medvedev state machines, a subclass of Moore machines which directly output the current state, with each state naturally encoding a specific count value. Since the state register of such machines is directly connected to the counter outputs, encoding logic is not needed and output delays are minimized.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/wiki/Counter_(digital)
