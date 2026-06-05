Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#----------------------------------------------------------------------------#striding in python----------------------------------------------------------------------------------------#striding
a="data science"
a[::]
'data science'
a[::1]
'data science'
a[::2]
'dt cec'
b="cloud computing"
b[::4]
'cdmi'
b[::3]
'cucpi'
b[::6]
'cci'
b[3:6]
'ud '
b[:9]
'cloud com'
b[7:]
'omputing'
c="machine learning"
c[2:14:4]
'cea'
c[-2:-11:-3]
'nrl'
#-------------------------------------------------------------------------#list in python--------------------------------------------------------------------------------------------------
a=[3,3.5,"string",4+8j,True,False]
print(a)
[3, 3.5, 'string', (4+8j), True, False]
type(a)
<class 'list'>
a.append("Rupesh")

b=["krishna","gopi","harshit"]
b.append("rupesh")
b
['krishna', 'gopi', 'harshit', 'rupesh']
b.append("haapy","new")
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    b.append("haapy","new")
TypeError: list.append() takes exactly one argument (2 given)
b.append(["Happy","Bunny"])
b
['krishna', 'gopi', 'harshit', 'rupesh', ['Happy', 'Bunny']]
b.extend(["happy","bunny"])
b
['krishna', 'gopi', 'harshit', 'rupesh', ['Happy', 'Bunny'], 'happy', 'bunny']
b.insert(0,"new year")
b
['new year', 'krishna', 'gopi', 'harshit', 'rupesh', ['Happy', 'Bunny'], 'happy', 'bunny']
#-------index-------
a=["blue","red","green"]
a.index("green")
2
#--------copy()-----
a="blue"
a.copy()
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    a.copy()
AttributeError: 'str' object has no attribute 'copy'
a.copy("blue")
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    a.copy("blue")
AttributeError: 'str' object has no attribute 'copy'
\
b=["blue"]
b.copy()
['blue']
c=a.copy()
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    c=a.copy()
AttributeError: 'str' object has no attribute 'copy'
c=b.copy()
c
['blue']
#------------------sorting-----------------
#sort
a=["green","blue","red"]
a.sort()
a
['blue', 'green', 'red']
b=[7,,3,8,0,1,2,4,5,]
SyntaxError: invalid syntax
b=[7,3,8,0,1,2,4,5,]
b.sort()
b
[0, 1, 2, 3, 4, 5, 7, 8]
#-----------------reverse()-----------
a=["vijayawada","ap","india"]
a.reverse()
a
['india', 'ap', 'vijayawada']
a=[1,2,3,4,5,6,7,8,9,0,]
a.reverse()
a
[0, 9, 8, 7, 6, 5, 4, 3, 2, 1]
#--------------------POP-----------
#pop-->like delet
a=["india","ap","gov"]
a.pop(1)
'ap'
a
['india', 'gov']
#--------------------remove()------------
#remove()
a=["python","english"]
a.remove("python")
a
['english']
#-----------------------length len()----------------
a=["hi","hello","happy"]
len(a)
3
b="hello"
len(b)
5
#-----------------------clear()--------------------
a=["python","redbull"]
a.clear()
a
[]
a.append("hi")
a
['hi']
#----------------------tuple()--------------
a=(2,3.3,"hello",3+4j,True,False)
print(a)
(2, 3.3, 'hello', (3+4j), True, False)
type(a)
<class 'tuple'>
len(a)
6
a.count(True)
1
a.index("hello')
        
SyntaxError: unterminated string literal (detected at line 1)
a.index("hello")
        
2
#------
        
a=[9,1,5,2,8,4,6,3,7,0]
        
b=[4,6,3,7,0]
        
c=[9,1,5,2,8]
        
b.sort()
        
b
        
[0, 3, 4, 6, 7]
c.sort()
        
c
        
[1, 2, 5, 8, 9]
print(b)
        
[0, 3, 4, 6, 7]
print(c)
        
[1, 2, 5, 8, 9]
print(b+c)
        
[0, 3, 4, 6, 7, 1, 2, 5, 8, 9]
>>> c=b+c
...         
>>> print(c)
...         
[0, 3, 4, 6, 7, 1, 2, 5, 8, 9]
>>> c.reverse()
...         
>>> c
...         
[9, 8, 5, 2, 1, 7, 6, 4, 3, 0]
>>> reverse(b)
...         
Traceback (most recent call last):
  File "<pyshell#103>", line 1, in <module>
    reverse(b)
NameError: name 'reverse' is not defined. Did you mean: 'reversed'?
>>> b.reverse()
...         
>>> b
...         
[7, 6, 4, 3, 0]
>>> c.reverse()
...         
>>> c
...         
[0, 3, 4, 6, 7, 1, 2, 5, 8, 9]
>>> a.reverse()
...         
>>> a
...         
[0, 7, 3, 6, 4, 8, 2, 5, 1, 9]
>>> a=[9,1,5,2,8,4,6,3,7,0]
...         
>>> a.reverse()
...         
>>> a
...         
[0, 7, 3, 6, 4, 8, 2, 5, 1, 9]
>>> a.revers(0:5)
...         
SyntaxError: invalid syntax
>>> print(b)
...         
[7, 6, 4, 3, 0]
>>> 
