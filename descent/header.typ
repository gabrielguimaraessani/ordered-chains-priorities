#set document(author: "Gabriel Magalhães Nunes Guimarães", title:"Rational identification of ordered difference chains at every depth",date:datetime(year:2026,month:12,day:28))
#let navy = rgb("#152f46")
#let teal = rgb("#006d66")
#let grey = rgb("#446274")
#let pale = rgb("#eef7f6")
#let light = rgb("#cbdcdd")
#let sans = "DejaVu Sans"
#let sf(body, sz: 9pt, col: teal) = text(body, font:sans, size:sz, fill:col)
#let top(title, subtitle) = {
  heading(level:1,title)
  block(above:5pt,below:13pt,width:100%,sf(subtitle,sz:10.3pt,col:grey))
}
#let claim(tag,body) = block(width:100%,inset:10pt,above:9pt,below:10pt,fill:pale,stroke:(left:2pt+teal))[
  #sf(upper(tag),sz:8.5pt) #v(1pt)
  #body
]
#let sub(body) = heading(level:2,body)
#let caption(body) = block(width:100%,above:4pt,below:8pt)[#sf(body,sz:8.6pt,col:grey)]
#set page(paper:"a4",margin:(top:21mm,bottom:21mm,left:21mm,right:21mm),
  header:context [#sf([ORDERED DIFFERENCES   /   RATIONAL IDENTIFICATION],sz:8pt) #h(1fr) #sf([PREPRINT],sz:8pt,col:grey)
  #v(-3pt)
  #line(length:100%,stroke:.5pt+light)],
  footer:context [#line(length:100%,stroke:.5pt+light)
   #v(-3pt)
   #sf([28 DECEMBER 2026   /   VERSION 1.0.0],sz:8pt,col:grey)#h(1fr)#sf([#counter(page).display("1")  /  #counter(page).final().at(0)],sz:8pt)])
#set text(font:"Libertinus Serif",size:11.6pt,fill:navy,lang:"en")
#set par(justify:true,leading:.66em,spacing:.8em)
#show heading.where(level:1): it => block(above:0pt,below:6pt)[#text(it.body,size:21.3pt,weight:"semibold")]
#show heading.where(level:2): it => block(above:12pt,below:6pt)[#text(it.body,size:13.6pt,weight:"semibold",fill:teal)]
#show math.equation.where(block:true): set block(above:7.6pt,below:7.6pt)
#show link: set text(fill:teal)
#let br=pagebreak
#let matab(..cells) = table(columns:(.9fr,1.3fr,1.35fr,1.3fr),align:(center,center,center,center),stroke:none,fill:(x,y)=>if y==0 {navy} else if calc.odd(y) {pale}, inset:6pt, ..cells)
#let th(body)=sf(body,sz:8.5pt,col:white)
#let tab(cols,..cells)=table(columns:cols,align:(x,y)=>if x==0{left}else{center},stroke:none,fill:(x,y)=>if y==0 {navy} else if calc.odd(y) {pale},inset:5pt,..cells)
#show heading.where(level:3): it => block(above:8pt,below:4pt)[#text(it.body,size:12.1pt,weight:"semibold",fill:grey)]
#set table(stroke:none,fill:(x,y)=>if y==0 {pale} else if calc.odd(y) {rgb("#f4f6f6")})
#show table: set text(size:10pt)
#set math.equation(numbering:none)
#show math.equation.where(block:true): set text(size:11pt)
#show figure.where(kind:table): set figure(supplement:none)
#text(size:22pt,weight:"semibold")[Rational identification of ordered#linebreak()difference chains at every depth]
#v(2pt)
#sf([Proposed theorem and proof   /   Independent mathematical review pending],sz:9.5pt)
#v(6pt)
#text(size:12pt,weight:"semibold")[Gabriel Magalhães Nunes Guimarães] #h(1fr) #sf([#link("https://orcid.org/0000-0001-6289-2233")[ORCID 0000-0001-6289-2233]   ·   Version 1.0.0],sz:9pt)
#v(8pt)
