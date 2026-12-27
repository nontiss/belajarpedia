---
title: Tzena, Tzena, Tzena
category: Hebrew-language songs
summary: " Tzena, Tzena, Tzena " ( , "Come Out, Come Out, Come Out"), sometimes " Tzena, Tzena ", is a song, written in 1941 in Hebrew. Its music is by Issachar Miron (a.k.a.
tags: hebrew-language songs, 1941 songs, tzena
---

" Tzena, Tzena, Tzena " ( , "Come Out, Come Out, Come Out"), sometimes " Tzena, Tzena ", is a song, written in 1941 in Hebrew. Its music is by Issachar Miron (a.k.a. Stefan Michrovsky), a Polish emigrant in what was then the British Mandate of Palestine (now Israel), and the lyrics are by .
## History
Miron, born in 1919, left Poland at the age of 19 in the late 1930s, thus avoiding the Holocaust. In 1941, while serving in the Jewish Brigade of the British forces, he composed the melody for lyrics written by Chagiz. The song became popular in the British Mandate of Palestine and was played on the Kol Yisrael radio service.
Julius Grossman, who did not know who composed the song, wrote the so-called third part of "Tzena" circa November 1946. After hearing Pete Seeger performing "Tzena", with The Weavers as backing, Gordon Jenkins made an arrangement of the song for the Weavers with English lyrics. The Jenkins/Weavers version, released by Decca Records under catalog number 27077, was one side of a two-sided hit, reaching No. 2 on the Billboard magazine charts in 1950 while the flip side, "Goodnight, Irene", reached No. 1.
Cromwell Music Inc., a subsidiary of Richmond/TRO, claimed the rights to the song, and had licensed the Decca release. They alleged the music to have been composed by a person named Spencer Ross. In reality this turned out to be a fictitious persona constructed to hide the melody's true authorship. Mills Music, Inc., Miron's publisher, sued Cromwell and won. The presiding judge also dismissed Cromwell's claim that the melody was based on a traditional folk song and was thus in the public domain.
## Covers
The original English lyrics, written by Mitchell Parish, were greatly altered in the version recorded by the Weavers. Other charting versions in 1950 were recorded by Vic Damone ( Billboard pos. 6), Ralph Flanagan & His Orchestra, and Mitch Miller's Orchestra.
The New York Times obituary of Issachar Miron lists the following artists who covered "Tsena Tsena": "It was sung in some 39 languages and was performed and recorded by numerous leading artists in the United States, including Pete Seeger, Frank Sinatra, Bing Crosby, Nat King Cole, Judy Garland, Dusty Springfield, Connie Francis, Vic Damone, Chubby Checker, the Smothers Brothers and Arlo Guthrie."
- Guitarist Chet Atkins recorded an instrumental version of "Tzena, Tzena, Tzena" on his 1960 album The Other Chet Atkins .
- 1960: Connie Francis, Connie Francis Sings Jewish Favorites , Universal Records
- 1961: The Springfields, album Kinda Folksy , a cover of the version by The Weavers described by Richie Unterberger as "a ridiculously brassy arrangement"
- 1961: A humorous version titled "Tzena, Tzena, Tzena, Tzena" was recorded by the Smothers Brothers on their 1961 debut album, The Smothers Brothers at the Purple Onion .
- 1961 Canada, 1962, USA The Barry Sisters, album Shalom as part of Side A, track 1: "Izraeli Medley" ("Artza Alinu Tzena-Tzena")
- 1964: Chubby Checker, on Chubby's Folk Album
## Text
צאנה צאנה צאנה צאנה הבנות וראינה
חיילים במושבה
אל נא אל נא אל נא תתחבאנה
מבן חייל איש צבא
Tzena, tzena, tzena, tzena ha-banot u-r'ena
ħayalim ba-moshava;
Al na, al na, al na, al na,
al na titħab'ena Mi-ben ħayal, ish tzava.
Go out, go out, go out girls and see
soldiers in the moshava;
Do not, do not, do not hide yourself away
from a virtuous man [a pun on the word for "soldier"], an army man.
## Melody
\version "2.24.4"
\header { tagline = ##f }
\paper { paper-height = 340\mm }
\layout { indent = 0
\context { \Score \remove "Bar_number_engraver" }
\context { \Voice \remove "Dynamic_engraver" }
global = { \key c \major }
kords = \chordmode { \repeat volta 2 { c2\p c:7 | f d:7 | g g:7 | } \alternative { { c1 } { c1 } } }
chordNames = { \global \time 4/4 \set midiInstrument = "acoustic guitar (nylon)"
\kords \kords \kords
melody = \new Voice = "melody" \relative c' { \global \time 4/4 \autoBeamOff \set midiInstrument = "clarinet"
\set Score.rehearsalMarkFormatter = #format-mark-box-alphabet \mark \default
\repeat volta 2 { c8\ff c e g f e d c | f8. f16 f8-. f-. f-. e d c | g'2~ g8 e f d | } \alternative { { e1 } { c1 } }
\mark \default \repeat volta 2 { c'4. b8 a4. g8 | a8. a16 a8-. a-. a-. a r4 | b4 b b8 g a b | } \alternative { { c4 (b a g) } { c1 } }
\mark \default \repeat volta 2 { c4-. c-. c-. c-. | \set midiInstrument = "gunshot" \xNote { d8\ffff }
\set midiInstrument = "clarinet" d4\ff c8 b c b a | g4 f e d | }
\alternative { { c8 d e f g a b g } { c-. c-. r2. } } \bar "|."
from
Tzena, tzena, tzena, tzena habanot, urena
chayalim bamoshava.
Al-na, al-na, al-na, al-na,
Al-na titchabena miben-chayil ish tzava.
Go forth, daughters, and see
soldiers in the settlement.
Do not
Do not be afraid of a soldier, one of the army.
from
צאנה צאנה צאנה צאנה הבנות וראינה
חיילים במושבה
אל נא אל נא אל נא תתחבאנה
מבן חייל איש צבא
transliterated by Google translate:
tsana tsana tsana tsana havnut veraina haylim bemushva el na el na el na titchavana mevan hail ish tzva
from Wikitext -> Google translate
צֶאנָה, צֶאנָה, צֶאנָה, צֶאנָה
הַבָּנוֹת וּרְאֶינָה חַיָּלִים בַּמּוֹשָׁבָה;
אַל נָא, אַל נָא, אַל נָא, אַל נָא, אַל
נָא תִּתְחַבֶּאנָה מִבֶּן חַיָּל, אִישׁ צָבָא
tzana, tzana, tzana, tzana habanot ur'ena hayalim bemoshava; al na, al na, al na, al na, al na titchabena maban hayal, ish tzava
verse = \new Lyrics = "VerseA" \lyricsto "melody" {
Tze -- na, tze -- na, "" tze -- na, tze -- na, tze -- na, tze -- na, tze -- na
tze -- na, ha -- ba -- not u -- r’e -- na. Tz -- na.
rightA = { c8-.\p g16 (b c8-.) c16 (d e8) g f e | a,4~ (a8 cis d4) a8 c | b (a16 g f8-.) g16 (a b8-.) g a b }
rightB = { c16 (b a g a g f e g f e d e g a b) }
right = \relative c { \global \set Staff.midiInstrument = "acoustic grand"
\repeat volta 2 { \rightA } \alternative { { \rightB } { \rightB } }
\repeat volta 2 { \rightA } \alternative { { \rightB } { \rightB } }
\repeat volta 2 { \rightA } \alternative { { \rightB } { c8-. c-. r2. } }
leftA = { c4-.\p e-. g-. e-. | f8 (c f a d a fis d) | g4-. d-. b-. g-. | }
leftB = { c' (b a g) }
left = { \global
\repeat volta 2 { \leftA } \alternative { { \leftB } { \leftB } }
\repeat volta 2 { \leftA } \alternative { { \leftB } { \leftB } }
\repeat volta 2 { \leftA } \alternative { { \leftB } { c'8-. c'-. r2. } }
\score {
\layout { }
\score { \unfoldRepeats { > }
\midi { \tempo 4=112
\context { \Score midiChannelMapping = #'instrument }
\context { \Staff \remove "Staff_performer" }
\context { \Voice \consists "Staff_performer" }

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Tzena%2C_Tzena%2C_Tzena&oldid=1390444668
