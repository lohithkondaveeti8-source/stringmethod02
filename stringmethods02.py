Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #join
>>> a="python","java","c++"
>>> "".join(a)
'pythonjavac++'
>>> " ".join(a)
'python java c++'
>>> #formatting
>>> a=10
>>> b=20
>>> print(a+b)
30
>>> print("the sum is",a+b)
the sum is 30
>>> a="lohith"
>>> prnt("the name is",a)
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    prnt("the name is",a)
NameError: name 'prnt' is not defined. Did you mean: 'print'?
>>> print("the name is",a)
the name is lohith
>>> #concatenation
>>> a="python"
>>> b="java"
>>> print(a+b)
pythonjava
>>> print(a+" "+b)
python java
>>> fname="lohith"
>>> lname="kumar"
>>> print(fname+" "+lname).title
lohith kumar
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    print(fname+" "+lname).title
AttributeError: 'NoneType' object has no attribute 'title'
>>> print((fname+" "+lname).title())
Lohith Kumar
>>> print(fname.title()+" "+lname.title())
Lohith Kumar
>>> #format method()
>>> a="lohith"
>>> b="teja"
>>> print("hello {}{}".format())
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    print("hello {}{}".format())
IndexError: Replacement index 0 out of range for positional args tuple
print("hello {}{}".format(a,b))
hello lohithteja
print("hello {} {}".format(a,b))
hello lohith teja
print("hello{}\n hello{}".format(a,b))
hellolohith
 helloteja
print("hello {}\n hello {}".format(a,b))
hello lohith
 hello teja
#fstring
 
a="lohith"
b="teja"
print(f"hello {a}{b}")
hello lohithteja
print(f"hello {a} hello {a}")
hello lohith hello lohith
print(f"hello {a}\n hello {b}")
hello lohith
 hello teja
print(f"('hello') {a}\n ('hello') {b}")
('hello') lohith
 ('hello') teja
a=20
b=5
c=10
d=10
print("the mul of",a,b)
the mul of 20 5
a=3
b=8
print("the mul of"a,b)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print("the mul of",a,b)
the mul of 3 8
print(a*b)
24
print("a,b".format())
a,b
a=5
b=4
print("the product is()".format(a*b))
the product is()
print("the product is{}".format(a*b))
the product is20
a="i am lohith kumar"
a=[13]+a[14]+a[15]+a[16]+a[17]
Traceback (most recent call last):
  File "<pyshell#53>", line 1, in <module>
    a=[13]+a[14]+a[15]+a[16]+a[17]
TypeError: can only concatenate list (not "str") to list
a="vijayawada is a royal city"
a[16]+a[17]+a[18]+a[19]
'roya'
a[22]+a[23]+a[24]+a[25]
'city'
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]+a[6]+a[7]+a[7]+a[8]+a[9]
'vijayawaada'
a="i am in python class"
a[-6]+a[-7]
' n'
a[7]+a[8]+a[9]+a[10]+a[11]+a[12]
' pytho'
a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'class'
a[-18]+a[-17]
'am'
#slicing
a="codegnaa"
a[0]+a[2]+a[3]+a[4]
'cdeg'
a="work until you succed"
a[4:10]
' until'
a[11:13]
'yo'
a[11:14]
'you'
a[0:3]
'wor'
a[0:4]
'work'
a="i am learning python"
a[-15:-10]
'learn'
a[-7:-1]
' pytho'
a[-6:-1]
'pytho'
a[-6:-0]
''
a[-6:]
'python'
