---
title: Tritone substitution
category: Altered chords
summary: The tritone substitution is a common chord substitution found in both jazz and classical music. Where jazz is concerned, it was the precursor to more complex substitution patterns like Coltrane changes.
tags: altered chords, chord substitution, tritones, tritone, substitution
---

The tritone substitution is a common chord substitution found in both jazz and classical music. Where jazz is concerned, it was the precursor to more complex substitution patterns like Coltrane changes. Tritone substitutions are sometimes used in improvisation—often to create tension during a solo. Though examples of the tritone substitution, known in the classical world as an augmented sixth chord, can be found extensively in classical music since the Renaissance period, they were not heard outside of classical music until they were brought into jazz by musicians such as Dizzy Gillespie and Charlie Parker in the 1940s, as well as Duke Ellington, Art Tatum, Coleman Hawkins, Roy Eldridge and Benny Goodman.
The tritone substitution can be performed by exchanging a dominant seventh chord for another dominant seventh chord which is a tritone away from it. For example, in the key of C major one can use D instead of G (D is a tritone away from G, and G is the dominant of C).
## Summary
In tonal music, a conventional perfect cadence consists of a dominant seventh chord followed by a tonic chord. For example, in the key of C major, the chord of G is followed by a chord of C. In order to execute a tritone substitution, a common variant of this progression, one would replace the dominant seventh chord with a dominant chord that has its root a tritone away from the original:
Franz Schubert's String Quintet in C major concludes with a dramatic final cadence that uses the third of the above progressions. The conventional G chord is replaced in bars 3 and 4 of the following example with a D chord, with a diminished fifth (G as the enharmonic equivalent of A ); a chord otherwise known as a 'French sixth':
\header { tagline = ##f }
\layout { \context { \Staff \remove "Time_signature_engraver" } }
\new StaffGroup
\tuplet 3/2 { c8\!( d e } \tuplet 3/2 { f g a } \tuplet 3/2 { b c d } e16 f g a)
b1~\fff
b1
c4-. r r2
c,,4-. r r2
\appoggiatura des8 c1*3/4\fermata\> s4\! | \bar "|."
\new Staff \with { instrumentName = "Violin II" } \relative c' {
g1~\fz\>
4\!( )
1~\fff
q1
4-. r r2
c,4-. r r2
\appoggiatura des8 c1*3/4\fermata\> s4\!
\new Staff \with { instrumentName = "Viola" } \relative c {
\clef alto
e!1(\fz\>
c'4)(\! e g c)
f1~\fff
f1
e4-. r r2
4-. r r2
\appoggiatura des,8 c1*3/4\fermata\> s4\!
\new Staff \with { instrumentName = "Violoncello" } \relative c, {
\clef bass
4 r r2
r4 c-. c-. c-.
\appoggiatura es8 des1~\fff\startTrillSpan
des1*7/8 s8\stopTrillSpan
\grace { c32 des } c4-. r r2
c4-. r r2
\appoggiatura des8 c1*3/4\fermata\> s4\!
\new Staff \with { instrumentName = "Violoncello" } \relative c, {
\clef bass
c1~
c4 c-. c-. c-.
\appoggiatura es8 des1~\fff\startTrillSpan
des1*7/8 s8\stopTrillSpan
\grace { c32 des } c4-. r r2
c4-. r r2
\appoggiatura des8 c1*3/4\fermata\> s4\!
Christopher Gibbs (2000, p. 105) says of this ending: "within the last movement of the quintet, darker forces continue to lurk: the piece ends with a manic coda building to a dissonant fortissimo chord with a D trill in both cellos, and then a final tonic inflected by a D appoggiatura... The effect is overwhelmingly powerful."
The closing bars of the first movement of Schubert's Piano Sonata in A major, D959 use both a conventional perfect cadence and a cadence featuring a tritone substitution, this time in the form of an 'Italian Sixth.' Bars 345-9 end with a regular cadence in A major. Instead of repeating this pattern to conclude the movement, the bars that follow replace the E chord with a B .
There are similarities here with the ambivalent ending of Richard Strauss's tone poem Also sprach Zarathustra , which features a French Sixth in the 2nd and 4th bars of the following: Here, according to Richard Taruskin, "Strauss contrived an ending that seemed to die away on an oscillation between tonics on B and C, with C ... getting the last word. Had B been given the last word, or were the extreme registers reversed, the ploy would not have worked. It would have been obvious that the C (though placed many octaves lower than its rival, in a register the ear is used to associating with the fundamental bass) was, in functional terms, making a descent to the tonic B as part of a "French sixth" chord... Rather than an ending in two keys, we are dealing with a registrally distorted, interrupted, yet functionally viable cadence on B."
## Analysis
## Jazz / Pop
A tritone substitution is the substitution of one dominant seventh chord (possibly altered or extended) with another that is three whole steps (a tritone) from the original chord. In other words, tritone substitution involves replacing V 7 with II 7 In a G 7 chord, the third is B and the seventh is F; in its tritone substitution, D 7 , the third is F and the seventh is C (enharmonically B ).
Edward Sarath calls tritone substitutions a "non-diatonic practice that is indirectly related to applied chord functions... yield[ing] an alternative melodic pathway in the bass to the tonic triad." Patricia Julien says it involves replacing "harmonic root movement of a fifth with stepwise root movements (e.g., G 7 –C becomes D 7 –C) so that although stepwise root movement is involved, the relationship between the chords is functional".
The original dominant pitch (the sharp fourth, also called sharp eleventh or flat fifth, relative to the original root) is often added to the tritone substitute dominant, due to that note's importance melodically and tonally – this is one of the ways in which substitute dominants may sound and function somewhat differently than conventional dominant chords. (However, sharp elevenths can also occur on non-substituted dominant chords in jazz.) The substitute dominant may be used as a pivot chord in modulation. Since it is the dominant chord a tritone away, the substitute dominant may resolve down a fifth, to a tonic chord a tritone away from the previous tonic (for example, in F one may feature a ii–V on C, which with a substitute dominant resolves to G , a distant key from F). Resolution from the substituted chord to the original tonic is also common.
Tritone substitutions are also closely related to the altered chord used commonly in jazz. Jerry Coker explains:

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Tritone_substitution&oldid=1385563628
