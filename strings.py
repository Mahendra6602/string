Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
#len()
a="Mahendra"
len(a)
8
b="Mahendra ommi"
len(a)
8
len(b)
13
c=""
len(c)
0
d=" "
len(d)   #in len we use numbers start from 1 to infinity,in INDEXING numbers starting from 0- infinity
1
#count:count is used for repeting words or sentence
count(a)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a="twinkle twinkle little star"
count(a)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
#we do by useing any variable before the method
a.count("twinkle")
2
a.count("e")
3
a.count(" ")
3
# find a string
a="code"
a[1]
'o'
a.find("d")
2
a.find("e")#it tells the position of value
3
b="hello"
b.find("l")
2
#if we want both two l's then we want to use this
b[2:4]
'll'
#escape sequences
#\n - new line
#\t tab space
a="name\nmobile\nmaild\nclg/n"
print(a)
name
mobile
maild
clg/n
clg/n
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    clg/n
NameError: name 'clg' is not defined
b="name:mahendra\nmob:778012660\nmailid:mahendraommi17@gmail.com\nclg:pscmr"
print(b)
name:mahendra
mob:778012660
mailid:mahendraommi17@gmail.com
clg:pscmr
c="name:mahe\nclg:pscmr\n"
print(c)
name:mahe
clg:pscmr

#replace replacing if you want to replace another sentence in place of previous one
v="wait until you succeed"
a.replace("wait","work")#in this wait place work is added
'name\nmobile\nmaild\nclg/n'
v.replace("wait","work")
'work until you succeed'
b="wait wait until you succeed"
b.replace("wait","work",1)
'work wait until you succeed'
#upper()
a="HI"
b.lower()
'wait wait until you succeed'
a.lower()
'hi'
b="python"
b.upper(0)
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    b.upper(0)
TypeError: str.upper() takes no arguments (1 given)
c[0].upper()
'N'
m="python"
m[0].upper()
'P'
m.capitalize()
'Python'
#for capitalizing based on our situation
a="python course"
a.title()
'Python Course'
c="i am in class"
c.title()
'I Am In Class'
#checking some condition
a="java"
a.isupper()
False
a.islower()
True
a.isdigit()
False
a.isalpha()#alphabets
True
b="python course"
b.isalpha()
False
c="pythoncourse"
c.isalpha()
True
d=1234
d.isdigit
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    d.isdigit
AttributeError: 'int' object has no attribute 'isdigit'
d="1234"
d.isdigit()#we want to do in this way
True
e="mahe0011"
e.isalnum()#alnum is alphabets & numbers
True
c="mahe@3345"#in this one special character is there,then only it shows false
c.isalnum()
False
#startswith and endswith
a="hello mahe"
a.startswith("h")
True
a.endswith("e")
True
#strip(): two types:used for removing th spaces:1.lstrip(),2.rstrip()
a="               mahe              "
a.strip()
'mahe'
a.lstrip()
'mahe              '
a.rstrip()
'               mahe'
#split:it split the sentence and put it in a single list[]
a="python java c c++"
a.split()
['python', 'java', 'c', 'c++']
b="i am in vij"
b.split()
['i', 'am', 'in', 'vij']
c="codegnan"
c.split()
['codegnan']
#join:group of words merging
>>> a="vij hyd viz"
>>> "".join(a)
'vij hyd viz'
>>> b="vij","hyd","viz"
>>> "".join(b)
'vijhydviz'
>>> " ".join(b)
'vij hyd viz'
>>> "m".join(b)#add m to each action
'vijmhydmviz'
>>> #concatination
>>> fname="mahe"
>>> lname="nothing"
>>> print(fname+lname)
mahenothing
>>> print(a+" "+b)#adding space
Traceback (most recent call last):
  File "<pyshell#104>", line 1, in <module>
    print(a+" "+b)#adding space
TypeError: can only concatenate str (not "tuple") to str
>>> print(fname+" "+lname)
mahe nothing
>>> print(fname.title()+" "+lname.title())#change first letter captial by using tittle
Mahe Nothing
>>> print(fname+" "+lname.title())#just one time use title-easy
mahe Nothing
>>> #formatting: additional data adding,for doing this we want to use coma(,)
>>> a=4
>>> b=8
>>> print(a+b)
12
>>> print("the sum is",a+b)#adding purpose
the sum is 12
>>> x="vij"
>>> print("city is",x)
city is vij
>>> #format method
>>> a="mahe"
>>> b="ommi"
>>> print("hello",a+b)
hello maheommi
>>> print("hello {}{}".format(a,b))#main use this method
hello maheommi
>>> print("hello {}oii{}".format(a,b))
hello maheoiiommi
>>> #fstring
>>> a="sita"
>>> b="ram"
>>> print(f"hello {a}{b}")
hello sitaram
>>> print(f"hello {a} hello {b}")
hello sita hello ram
