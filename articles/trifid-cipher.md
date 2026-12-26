---
title: Trifid cipher
category: Classical ciphers
summary: The trifid cipher is a classical cipher invented by Félix Delastelle and described in 1902.
tags: classical ciphers, trifid, cipher
---

The trifid cipher is a classical cipher invented by Félix Delastelle and described in 1902. Extending the principles of Delastelle's earlier bifid cipher, it combines the techniques of fractionation and transposition to achieve a certain amount of confusion and diffusion: each letter of the ciphertext depends on three letters of the plaintext and up to three letters of the key.
The trifid cipher uses a table to fractionate each plaintext letter into a trigram, mixes the constituents of the trigrams, and then applies the table in reverse to turn these mixed trigrams into ciphertext letters. Delastelle notes that the most practical system uses three symbols for the trigrams: In order to split letters into three parts, it is necessary to represent them by a group of three signs or numbers. Knowing that n objects, combined in trigrams in all possible ways, give n × n × n = n 3 , we recognize that three is the only value for n ; two would only give 2 3 = 8 trigrams, while four would give 4 3 = 64, but three give 3 3 = 27.
## Description
As discussed above, the cipher requires a 27-letter mixed alphabet: we follow Delastelle by using a plus sign as the 27th letter. A traditional method for constructing a mixed alphabet from a key word or phrase is to write out the unique letters of the key in order, followed by the remaining letters of the alphabet in the usual order. For example, the key FELIX MARIE DELASTELLE yields the mixed alphabet FELIXMARDSTBCGHJKNOPQUVWYZ+.
To each letter in the mixed alphabet we assign one of the 27 trigrams (111, 112, ..., 333) by populating a 3 × 3 × 3 cube with the letters of the mixed alphabet, and using the Cartesian coordinates of each letter as the corresponding trigram.
From this cube we build tables for enciphering letters as trigrams and deciphering trigrams as letters:
The encryption protocol divides the plaintext into groups of fixed size (plus possibly one short group at the end): this confines encoding errors to the group in which they occur, an important consideration for ciphers that must be implemented by hand. The group size should be coprime to 3 to get the maximum amount of diffusion within each group: Delastelle gives examples with groups of 5 and 7 letters. He describes the encryption step as follows: We start by writing vertically under each letter, the numerical trigram that corresponds to it in the enciphering alphabet: then proceeding horizontally as if the numbers were written on a single line, we take groups of three numbers, look them up in the deciphering alphabet, and write the result under each column.
For example, if the message is aide-toi, le ciel t'aidera , and the group size is 5, then encryption proceeds as follows:
a i d e-t o i l e c i e l t'a i d e r a
1 1 1.1 2 3 1 1.1 2 1 1 1.2 1 1 1 1.1 1
3.2 3 1.1 1.2 1 1.2 2.1 1 1.3 2.3 1 3.3
1 1.3 2 2 1 1.3 2 1 1 2.3 2 1 1 3.2 2 1
F M J F V O I S S U F T F P U F E Q Q C
In this table the periods delimit the trigrams as they are read horizontally in each group, thus in the first group we have 111 = F, 123 = M, 231 = J, and so on.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Trifid_cipher&oldid=1209607909
