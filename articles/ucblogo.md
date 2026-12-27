---
title: UCBLogo
category: Logo programming language family
summary: UCBLogo , also termed Berkeley Logo , is a programming language, a dialect of Logo, which is derived from Lisp. It is intended to be a "minimum Logo standard".
tags: logo programming language family, free educational software, educational programming languages, ucblogo
---

UCBLogo , also termed Berkeley Logo , is a programming language, a dialect of Logo, which is derived from Lisp. It is intended to be a "minimum Logo standard".
It has facilities for handling lists, files, input/output (I/O), and recursion.
It can be used to teach most computer science concepts, as University of California, Berkeley lecturer Brian Harvey did in his Computer Science Logo Style trilogy. It is free and open-source software released under a GNU General Public License (GPL).
## Design
Logo was designed in spirit of low threshold and no ceiling, which enables easy entry by novices and yet meet the needs of high-powered users. UCBLogo has a rudimentary graphical user interface (GUI), so several projects exist that provide a better interface. MSWLogo and its successor FMSLogo , for Microsoft Windows, are commonly used in schools in the United Kingdom and Australia. For input/output (I/O), text may be written to the command window (output stream) using and to the graphics window using .
Animations require both the ability to draw and to erase shapes. The process is the same, except that in the former, a line is deposited on the display device and in the latter a line is removed. Using the turtle analogy, the turtle's pen must paint, and the turtle's pen must erase. The turtle can be set to erase anything below it, using the command ( ), while the pen can be set to start drawing again with the command ( ), in UCBLogo.
## The pen
The analogy of a turtle with a pen attached to its tail is often used. The turtle's pen can be lifted and lowered, thus drawing a rudimentary dotted line.
An example code:
## Data
There are three data types in UCBLogo: the word, the list, and the array (a number is a special case of word). The interpreter detects the datatype by context; there is no static typing.
Prefixing a variable with a colon ( ) means the contents of , passing a variable by reference. The double quote symbol ( ) means the word is evaluated as itself : it is not paired as opening and closing quotes as happens in many other languages. A number is a special case of self-evaluation and can be used with or without a preceding quote.
Variable assignment is handled with the command:
takes 2 parameters, the second of which here is . takes two 'parameters' and is an 'operation', thus the calculation is possible.
Variables do not have to be declared before use; their scope is then global. A variable may be declared , then its scope is limited to that procedure and any procedures that it calls, which is termed dynamic scope . Calling a procedure with inputs (the name usually used for arguments in the Logo literature) also creates local variables that hold the argument values.
Logo inherits lists from Lisp, and they are its main method to store vectors. A list has the advantage over an array that it is infinitely expandable. A list can be considered to be a queue with the operators queue and dequeue, or a stack with the operations push and pop. A property list is a special list where the odd number items are property names, and the even are property values.
Logo provides several common control structures. There is one conditional structure, . There are three iteration commands ( , , and ). Recursion, rather than iteration, is Logo's preferred processing paradigm.
Logo also provides list-based control structures. The basic idea is of two lists:
Each of the commands is applied in turn to each of the data items. There are several of these template commands with names like and . They represent four flavours of template iteration, known as explicit-slot, named-procedure, named-slot (or Lambda), and procedure-text.
## Syntax
Commands may be written on one line, or more. Many commands have mnemonic short forms; for example and are coded and respectively. This makes the input less onerous. Anything written after the (semicolon) is ignored, allowing the coder to insert comments.
The Hello World program in Logo looks like this:
Mathematics in Logo uses prefix or Polish notation , like: . Infix is also available.
Each line is made up of function calls, of which there are two types: commands (which usually do something—effects—but do not return a value) like , and operations (which just return a value, its output) like , or .
A command is similar to a Pascal procedure, and an operation is similar to a Pascal function. A special subset of operations, called predicates, which just output the word or , are conventionally written with a final . Examples include , , and . Expressions can be primitives, or can be defined by the user. Expressions can take zero, one or more parameters.
Procedures can be defined on the command line, using the ... pair:
TO CHAIR
REPEAT 4 [FD 100 RT 90] FD 200
END
Logo can pass extra information to its words, and return information. The procedure (word) is instructed to expect something and give that something a name. The colon is used for this purpose.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=UCBLogo&oldid=1377466521
