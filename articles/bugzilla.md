---
title: Bugzilla
category: Perangkat lunak bebas
summary: Bugzilla adalah sebuah perangkat lunak untuk penanganan bug yang awalnya dikembangkan dan digunakan oleh Yayasan Mozilla.
tags: perangkat lunak bebas, perangkat lunak pelacakan isu, perangkat lunak perl, bugzilla
---

Bugzilla adalah sebuah perangkat lunak untuk penanganan bug yang awalnya dikembangkan dan digunakan oleh Yayasan Mozilla. Karena Bugzilla adalah perangkat lunak gratis dan berbasis web dan juga perangkat lunak bebas, menyebabkan Bugzilla menjadi salah satu pilihan utama untuk penanganan bug di dunia.
Bugzilla membutuhkan web server seperti Apache dan sistem basis data seperti MySQL atau PostgreSQL agar bisa berfungsi. Bug dapat didaftarkan oleh siapa saja dan akan dianalisis oleh pengembang perangkat lunak. Bugzilla memiliki banyak fitur-fitur seperti pemilihan status bug, contoh tampilan ( screenshot ) dan lain sebagainya.
## Sejarah
Bugzilla pada awalnya ditulis oleh Terry Weissman pada tahun 1998 untuk digunakan oleh proyek-proyek Mozilla.org. Bugzilla kemudian digunakan oleh Netscape Communication sebagai sistem pelacak kesalahan dari Netscape Communicator. Bugzilla awalnya ditulis dengan Tcl, kemudian Terry memutuskan untuk menulisnya dengan Perl dengan pertimbangan dan harapan akan lebih banyaknya kontribusi dari pemrogram lainnya mengingat Perl adalah bahasa pemrograman yang lebih populer pada saat itu.
Bugzilla 2.0 sebagai hasil dari penulisan ulang kode program dengan Perl, dan merupakan versi pertama yang dirilis ke publik melalui CVS. Pada April 2000, Weissman menyerahkan kontrol atas proyek Bugzilla ke Tara Hernandez. Di bawah Tara, pengembangan Bugzilla menjadi lebih ke arah kontrol komunitas. Pada Juli 2001, Tara menyerahkan kontrol proyek ke Dave Miller yang masih memimpin per April 2007.
Bugzilla 3.0 dirilis pada 10 Mei 2007 dengan pengembangan antara lain antarmuka pengguna yang lebih bagus, kemampuan XML-RPC, field-field dan resolusi suai, dukungan mod perl, pencarian tersimpan berbagi, pengembangan UTF8 dsb.
Bugzilla telah digunakan di sejumlah proyek besar antara lain:
- MediaWiki (
- Mozilla (
- Kernel Linux (
- Gnome (
- KDE (
- Apache (
- OpenOffice (
- Red Hat ( )
- Mandrake ( )
- Gentoo (
- Novell (
- NASA ( )
## Timeline
Define $now = 24/01/2011
Define $width = 556
Define $warning = 436 # $width - 120
ImageSize = width:800 height:500
PlotArea = left:40 right:10 bottom:100 top:10
DateFormat = dd/mm/yyyy
Period = from:01/01/1998 till:$now
TimeAxis = orientation:hor
Alignbars = justify
Legend = orientation:vertical position:bottom columns:4
- Color definitions #
Colors =
id:col2.0 value:orange Legend:Bugzilla_2.0-2.12
id:col2.14 value:blue Legend:Bugzilla_2.14
id:col2.16 value:green Legend:Bugzilla_2.16
id:col2.18 value:magenta Legend:Bugzilla_2.18
id:col2.20 value:teal Legend:Bugzilla_2.20
id:col2.22 value:orange Legend:Bugzilla_2.22
id:col3.0 value:blue Legend:Bugzilla_3.0
id:col3.2 value:green Legend:Bugzilla_3.2
id:col3.4 value:magenta Legend:Bugzilla_3.4
id:col3.6 value:teal Legend:Bugzilla_3.6
id:col2.0-l1 value:gray(0.2)
id:col2.0-l2 value:gray(0.3)
id:colbg value:gray(0.98)
id:colgrmaj value:gray(0.5)
id:colgrmin value:gray(0.8)
id:lighttext value:rgb(0.5,0.5,0.5)
ScaleMajor = gridcolor:colgrmaj unit:year increment:1 start:01/01/1998
ScaleMinor = gridcolor:colgrmin unit:month increment:3 start:01/01/1998
BackgroundColors = canvas:colbg
PlotData=
- 2.0 filled bar #
bar:2.0 width:35 from:26/08/1998 till:27/04/2001 color:col2.0 mark:(line,col2.0)
- 2.0 line & text for first version every year #
bar:2.0 mark:(line,col2.0-l1) align:center fontsize:S
at:26/08/1998 text:"2.0" shift:(0,-15)
at:20/01/1999 text:"2.2"
at:09/05/2000 text:"2.10"
at:27/04/2001 text:"2.12" shift:(0,5)
- 2.0 line for all other versions #
bar:2.0 mark:(line,col2.0-l2)
at: 30/04/1999 # 2.4
at: 30/08/1999 # 2.6
at: 19/11/1999 # 2.8
- 2.14 filled bar #
bar:2.14 width:35 from:29/08/2001 till:02/01/2003 color:col2.14 mark:(line,col2.14)
- 2.14 line & text for first version every year #
bar:2.14 mark:(line,col2.0-l1) align:center fontsize:S
at:29/08/2001 text:"2.14" shift:(0,-15)
at:05/01/2002 text:"2.14.1"
at:02/01/2003 text:"2.14.5" shift:(0,5)
- 2.14 line for all other versions #
bar:2.14 mark:(line,col2.0-l2)
at: 07/06/2002 # 2.14.2
at: 28/07/2002 # 2.14.3
at: 30/09/2002 # 2.14.4
- 2.16 filled bar #
bar:2.16 width:35 from:28/07/2002 till:20/02/2006 color:col2.16 mark:(line,col2.16)
- 2.16 line & text for first version every year #
bar:2.16 mark:(line,col2.0-l1) align:center fontsize:S
at:28/07/2002 text:"2.16" shift:(0,-15)
at:02/01/2003 text:"2.16.2"
at:03/05/2004 text:"2.16.5"
at:15/01/2005 text:"2.16.8"
at:20/02/2006 text:"2.16.11" shift:(0,5)
- 2.16 line for all other versions #
bar:2.16 mark:(line,col2.0-l2)
at: 30/09/2002 # 2.16.1
at: 25/04/2003 # 2.16.3
at: 03/11/2003 # 2.16.4
at: 10/07/2004 # 2.16.6
at: 24/10/2004 # 2.16.7
at: 11/05/2005 # 2.16.9
at: 18/05/2005 # 2.16.10
- 2.18 filled bar #
bar:2.18 width:35 from:15/01/2005 till:15/10/2006 color:col2.18 mark:(line,col2.18)
- 2.18 line & text for first version every year #
bar:2.18 mark:(line,col2.0-l1) align:center fontsize:S
at: 15/01/2005 text:"2.18" shift:(0,-15)
at: 20/02/2006 text:"2.18.5"
at: 15/10/2006 text:"2.18.6" shift:(0,5)
- 2.18 line for all other versions #
bar:2.18 mark:(line,col2.0-l2)
at: 11/05/2005 # 2.18.1
at: 07/07/2005 # 2.18.2
at: 09/07/2005 # 2.18.3
at: 30/09/2005 # 2.18.4
- 2.20 filled bar #
bar:2.20 width:35 from:30/09/2005 till:06/11/2008 color:col2.20 mark:(line,col2.20)
- 2.20 line & text for first version every year #
bar:2.20 mark:(line,col2.0-l1) align:center fontsize:S
at: 30/09/2005 text:"2.20" shift:(0,-15)
at: 20/02/2006 text:"2.20.1"
at: 02/02/2007 text:"2.20.4"
at: 04/05/2008 text:"2.20.6"
at: 06/11/2008 text:"2.20.7" shift:(0,5)
- 2.20 line for all other versions #
bar:2.20 mark:(line,col2.0-l2)
at: 22/04/2006 # 2.18.2
at: 15/10/2006 # 2.18.3
at: 23/08/2007 # 2.18.5
- 2.22 filled bar #
bar:2.22 width:35 from:22/04/2006 till:02/02/2009 color:col2.22 mark:(line,col2.22)
- 2.22 line & text for first version every year #
bar:2.22 mark:(line,col2.0-l1) align:center fontsize:S
at: 22/04/2006 text:"2.22" shift:(0,-15)
at: 02/02/2007 text:"2.22.2"
at: 04/05/2008 text:"2.22.4"
at: 02/02/2009 text:"2.22.7" shift:(0,5)
- 2.22 line for all other versions #
bar:2.22 mark:(line,col2.0-l2)
at: 23/08/2007 # 2.18.3
at: 12/08/2008 # 2.18.5
at: 06/11/2008 # 2.18.6
- 3.0 filled bar #
bar:3.0 width:35 from:09/05/2007 till:31/01/2010 color:col3.0 mark:(line,col3.0)
- 3.0 line & text for first version every year #
bar:3.0 mark:(line,col2.0-l1) align:center fontsize:S
at: 09/05/2007 text:"3.0" shift:(0,-15)
at: 08/01/2008 text:"3.0.3"
at: 02/02/2009 text:"3.0.7"
at: 31/01/2010 text:"3.0.11" shift:(0,5)
- 3.0 line for all other versions #
bar:3.0 mark:(line,col2.0-l2)
at: 23/08/2007 # 3.0.1
at: 18/09/2007 # 3.0.2
at: 04/05/2008 # 3.0.4
at: 12/08/2008 # 3.0.5
at: 06/11/2008 # 3.0.6
at: 03/02/2009 # 3.0.8
at: 11/09/2009 # 3.0.9
at: 05/11/2009 # 3.0.10
- 3.2 filled bar #
bar:3.2 width:35 from:29/11/2008 till:31/01/2010 color:col3.2 mark:(line,col3.2)
- 3.2 line & text for first version every year #
bar:3.2 mark:(line,col2.0-l1) align:center fontsize:S
at: 29/11/2008 text:"3.2" shift:(0,-15)
at: 02/02/2009 text:"3.2.1"
at: 31/01/2010 text:"3.2.6" shift:(0,5)
- 3.2 line for all other versions #
bar:3.2 mark:(line,col2.0-l2)
at: 03/02/2009 # 3.0.2
at: 30/03/2009 # 3.0.3
at: 08/07/2009 # 3.0.4
at: 11/09/2009 # 3.0.5
- 3.4 filled bar #
bar:3.4 width:35 from:28/07/2009 till:02/11/2010 color:col3.4 mark:(line,col3.4)
- 3.4 line & text for first version every year #
bar:3.4 mark:(line,col2.0-l1) align:center fontsize:S
at: 28/07/2009 text:"3.4" shift:(0,-15)
at: 31/01/2010 text:"3.4.5"
at: 02/11/2010 text:"3.4.9" shift:(0,5)
- 3.4 line for all other versions #
bar:3.4 mark:(line,col2.0-l2)
at: 01/08/2009 # 3.4.1
at: 11/09/2009 # 3.4.2
at: 05/11/2009 # 3.4.3
at: 18/11/2009 # 3.4.4
at: 08/03/2010 # 3.4.6
at: 24/06/2010 # 3.4.7
at: 05/08/2010 # 3.4.8
- 3.6 filled bar #
bar:3.6 width:35 from:13/04/2010 till:$now color:col3.6 mark:(line,col3.6)
- 3.6 line & text for first version every year #
bar:3.6 mark:(line,col2.0-l1) align:center fontsize:S
at: 13/04/2010 text:"3.6" shift:(0,-15)
at: 24/01/2011 text:"3.6.4"
- 3.6 line for all other versions #
bar:3.6 mark:(line,col2.0-l2)
at: 24/06/2010 # 3.6.1
at: 05/08/2010 # 3.6.2
at: 02/11/2010 # 3.6.3
TextData =
fontsize:S
textcolor:lighttext
pos:($warning, 80)
text:Updated on $now.
## Instalasi
Di catatan rilis untuk Bugzilla versi 2.18.3 disebutkan bahwa, instalasi Bugzilla membutuhkan beberapa perangkat lunak sebagai berikut:
- Basis data (umumnya MySQL)
- Perl 5
- Web server seperti Apache HTTP Server
- Mail Transfer Agent seperti Sendmail, qmail, Postfix, atau Exim

Sumber: Wikipedia Bahasa Indonesia (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://id.wikipedia.org/wiki/Bugzilla
