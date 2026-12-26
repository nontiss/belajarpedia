---
title: C programming/Arrays and strings
category: Buku pelajaran (Inggris)
summary: Strings, like from the intro exercise, aren't their own data type in C. They are arrays of . So, what are arrays?
tags: programming, arrays, strings
---

Strings, like from the intro exercise, aren't their own data type in C. They are arrays of . So, what are arrays?
## Arrays
Arrays let you store many values of the same type in a contiguous block of memory.
## Declaration
C arrays are declared in the following form:
For example, if we want an array of six integers (or whole numbers), we write in C:
For a six character array called letters ,
and so on.
## Initialization
You can also initialize as you declare. Just put the initial elements in curly brackets separated by commas as the initial value.
If we want to initialize an array with four integers, with 3, 1, 4, and 1 as the initial values:
Each value, or element , in an array is stored right next to each other in memory. The array can't be broken up by other data in memory; if we declared another variable i , its value would have to be stored either before or after all of a .
It's possible to put the dimension of the array in the initialization:
Usually, this is redundant. But, if we are initializing a huge array where we want the first few elements to be something and the rest to be zero, we can specify a dimension greater than the number of values we're initializing with:
The above example sets the first value of the array to 245, and the rest to 0.
## Accessing values
If we want to access a variable stored in an array, for example with the above declaration, the following code will store a 1 in the variable x :
Arrays in C are indexed starting at 0, as opposed to starting at 1. The first element of the array above is point . The index to the last value in the array is the array size minus one.
In the example above the subscripts run from 0 through 5. C does not guarantee bounds checking on array accesses. The compiler may not complain about the following (though the best compilers do):
During program execution, an out of bounds array access does not always cause a run time error. Your program may happily continue after retrieving a value from point[-1]. To alleviate indexing problems, the sizeof() expression is commonly used when coding loops that process arrays.
Many people use a macro that in turn uses sizeof() to find the number of elements in an array,
a macro variously named
"lengthof()",
"MY_ARRAY_SIZE()" or "NUM_ELEM()",
"SIZEOF_STATIC_ARRAY()",
etc.
Notice in the above example, the size of the array was not explicitly specified. The compiler knows to size it at 5 because of the five values in the initializer list. Adding an additional value to the list will cause it to be sized to six, and because of the sizeof expression in the for loop, the code automatically adjusts to this change. Good programming practice is to declare a variable size , and store the number of elements in the array in it.
size = sizeof(anArray)/sizeof(short)
## Multidimensional arrays
C also supports multi dimensional arrays (or, rather, arrays of arrays). The simplest type is a two dimensional array. This creates a rectangular array - each row has the same number of columns. To get a char array with 3 rows and 5 columns we write in C
char two_d ;
To access/modify a value in this array we need two subscripts:
or
Similarly, a multi-dimensional array can be initialized like this:
The number of columns must be explicitly stated; however, the compiler will find the appropriate amount of rows based on the initializer list.
There are also weird notations possible:
a[i] and i[a] refer to the same location. (This is explained later in the next Chapter.)
## Strings
C has no string handling facilities built in; consequently, strings are defined as arrays of characters. C allows a character array to be represented by a character string rather than a list of characters, with the null terminating character automatically added to the end. For example, to store the string "Merkkijono", we would write
or
In the first example, the string will have a null character automatically appended to the end by the compiler; by convention, library functions expect strings to be terminated by a null character. The latter declaration indicates individual elements, and as such the null terminator needs to be added manually.
Strings do not always have to be linked to an explicit variable. As you have seen already, a string of characters can be created directly as an unnamed string that is used directly (as with the printf functions.)
To create an extra long string, you will have to split the string into multiple sections, by closing the first section with a quote, and recommencing the string on the next line (also starting and ending in a quote):
While strings may also span multiple lines by putting the backslash character at the end of the line, this method is deprecated.
There is a useful library of string handling routines which you can use by including another header file.
This standard string library will allow various tasks to be performed on strings, and is discussed in the Strings chapter.

Sumber: Wikibooks Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikibooks.org/wiki/C_programming/Arrays_and_strings
