Python 3.13.13 (tags/v3.13.13:01104ce, Apr  7 2026, 19:25:48) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets
#sets{}
a={4,6.7,"mudhu",5+9j,True,False}
print(a)
{False, True, (5+9j), 4, 6.7, 'mudhu'}
type(a)
<class 'set'>

#add
a={4,5,6,7,8,9,10}
a.add(20)
a
{4, 5, 6, 7, 8, 9, 10, 20}


#isubset
a{2,3,4,5,6,7,8}
SyntaxError: invalid syntax
a={2,3,4,5,6,7,8}
b={5,6,7,8}
type(a)
<class 'set'>
a.issuset(b)
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    a.issuset(b)
AttributeError: 'set' object has no attribute 'issuset'. Did you mean: 'issubset'?
a.issubset(b)
False
b.issubset(a)
True


#issuperet
#issuperset
a={2,3,4,5,6,7,8}
b={5,6,7,8}
SyntaxError: multiple statements found while compiling a single statement
a.issuperset(b)
True



#union
a={2,3,4,5,7,8,9}
b={1,2,3,4,5,6,7}
a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 9}
a
{2, 3, 4, 5, 7, 8, 9}


#intersection
a={2,3,4,5,6,7,8,9}
b={12,11,13,14,15,16}
a.intersection(b)
set()
b.intersection(a)
set()
a={6,7,8,9,10,11,12}
b={10,12,11,14,15}
a.intersetion(b)
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    a.intersetion(b)
AttributeError: 'set' object has no attribute 'intersetion'. Did you mean: 'intersection'?
a.intersection(b)
{10, 11, 12}
b.intersection(a)
{10, 11, 12}



#update
a={2,3,4,5,6,7,8}
{6,7,8,9,10,11,12}
{6, 7, 8, 9, 10, 11, 12}
a.update(b)
a
{2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 14, 15}
a
{2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 14, 15}
b
{10, 11, 12, 14, 15}
b.update(a)
b
{2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 14, 15}
b
{2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 14, 15}


#difference
a={10,20,30,40,50,60,}
a={10,20,30,40,50,60,}
a.difference(a)
set()

a={10,20,30,40,50,60}
b={40,50,60,70,80,90}
a.difference(a)
set()

a.difference(b)
{10, 20, 30}
b.difference(a)
{80, 90, 70}


#symmetric_difference

a{2,3,4,5,6,7,8,9,10}
SyntaxError: invalid syntax

a={2,3,4,5,6,7,8,9,10}
b={4,5,6,7,8,9,10,11,12}
a.symmertric_difference(b)
Traceback (most recent call last):
  File "<pyshell#80>", line 1, in <module>
    a.symmertric_difference(b)
AttributeError: 'set' object has no attribute 'symmertric_difference'. Did you mean: 'symmetric_difference'?
a.symmetric_difference(b)
{2, 3, 11, 12}
b.symmetric_difference(a)
{2, 3, 11, 12}


#difference_update

a{1,2,3,4,5,6,7,8,9,10}
SyntaxError: invalid syntax

a={1,2,3,4,5,6,7,8,9,10}
b={4,5,6,7,8,9,10,11,12}
a.difference_update(b)
a
{1, 2, 3}
b.difference_update(a)
b
{4, 5, 6, 7, 8, 9, 10, 11, 12}



#intersection_update
a={11,12,13,14,15,16}
b={12,13,14,15,16,17}
a.intersection_update
<built-in method intersection_update of set object at 0x0000016DF83B10E0>
KeyboardInterrupt
a.intersection_update(b)
a={11,12,13,14,15,16}
b={12,13,14,15,16,17}
SyntaxError: multiple statements found while compiling a single statement



a={11,12,13,14,15,16}
b={12,13,14,15,16,17}
a.intersection_update(b)
a
{12, 13, 14, 15, 16}
b.intersection_update(a)
b
{12, 13, 14, 15, 16}





#symmetric_difference_update

a={1,2,3,4,5,6,7,8,9,10}
b={4,5,6,7,8,9,10,11,12}
a.symmetric_difference_update(b)
a
{1, 2, 3, 11, 12}
b.symmetric_difference_update(a)
b
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}





#copy,clear,pop

a={1,2,3,4,5,6,7}
b={4,5,6,7,8,9,2}
a.copy()
{1, 2, 3, 4, 5, 6, 7}
b.clear()
b
set()
a.pop()
1
b.pop()
Traceback (most recent call last):
  File "<pyshell#139>", line 1, in <module>
    b.pop()
KeyError: 'pop from an empty set'
a.remove(4)
a
{2, 3, 5, 6, 7}
b.remove(7)
Traceback (most recent call last):
  File "<pyshell#142>", line 1, in <module>
    b.remove(7)
KeyError: 7
b
set()




#discard

a={2,3,4,5,6}
b={4,5,6,7,8}
a.discard(4)
a
{2, 3, 5, 6}

#isdisjoint

a={2,3,4,5,6}
b=(1,7,8,9,10}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '('
a.isdisjoint(b)
False
a={2,3,4,5,6}
b={1,7,8,9,10}
a.isdisjoint(b)
True

a={1,2,3,4,5,6,7}
b={4,5,6,7,8,9,2}
b.isdisjoint(a)
False


#index

a={1,2,3,4,5,6,7}
b={4,5,6,7,8,9,2}
len(a)
7
a.index(4)
Traceback (most recent call last):
  File "<pyshell#174>", line 1, in <module>
    a.index(4)
AttributeError: 'set' object has no attribute 'index'

================= RESTART: C:/Users/pulim/OneDrive/Desktop/New folder/hw.py =================

================= RESTART: C:/Users/pulim/OneDrive/Desktop/New folder/hw.py =================




#setdefault

a={"city":"vijayawada"}
a.setdefault("name","mudhu")
'mudhu'
a
{'city': 'vijayawada', 'name': 'mudhu'}


a={"city":"vijayawada","year":2026}
a.setdefault("name","mudhu")
'mudhu'
a
{'city': 'vijayawada', 'year': 2026, 'name': 'mudhu'}


a={"college":"andhra loyola","branch":"vijayawada"}
a.pop()
Traceback (most recent call last):
  File "<pyshell#192>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
a.pop("college")
'andhra loyola'
a
{'branch': 'vijayawada'}


a={"name":"mudhu","mail id";"mudhu@gmail,com"}
SyntaxError: ':' expected after dictionary key

a={"name":"mudhu","mailid":"mudhu@gmail,com"}
a.popitem()
('mailid', 'mudhu@gmail,com')

a
{'name': 'mudhu'}


a={"city":"vijayawada","state":"ap"}
a.copy()
{'city': 'vijayawada', 'state': 'ap'}
a
{'city': 'vijayawada', 'state': 'ap'}
a.get("city")
'vijayawada'
a
{'city': 'vijayawada', 'state': 'ap'}
a.clear()
a
{}
b={}
b.update({"name":"mudhu"})
a
{}
b
{'name': 'mudhu'}



a={"idnos":[10,20,30,40],"names":["mudhu","santu","priya"],"marks":[60,90,80]}
print(a)
{'idnos': [10, 20, 30, 40], 'names': ['mudhu', 'santu', 'priya'], 'marks': [60, 90, 80]}
type(a)
<class 'dict'>
a.key()
Traceback (most recent call last):
  File "<pyshell#222>", line 1, in <module>
    a.key()
AttributeError: 'dict' object has no attribute 'key'. Did you mean: 'keys'?
a.keys()
dict_keys(['idnos', 'names', 'marks'])
a.vales()
Traceback (most recent call last):
  File "<pyshell#224>", line 1, in <module>
    a.vales()
AttributeError: 'dict' object has no attribute 'vales'. Did you mean: 'values'?
a.values()
dict_values([[10, 20, 30, 40], ['mudhu', 'santu', 'priya'], [60, 90, 80]])
>>> a.iteam()
Traceback (most recent call last):
  File "<pyshell#226>", line 1, in <module>
    a.iteam()
AttributeError: 'dict' object has no attribute 'iteam'. Did you mean: 'items'?
>>> a.items()
dict_items([('idnos', [10, 20, 30, 40]), ('names', ['mudhu', 'santu', 'priya']), ('marks', [60, 90, 80])])
>>> File "<pyshell#224>", line 1, in <module>
SyntaxError: invalid syntax
>>> 

>>> 
>>> 
>>> 
>>> 
>>> a={"name":"mudhu","city":"vijayawada","name":"mudhu"}
>>> print(a)
{'name': 'mudhu', 'city': 'vijayawada'}
>>> a={"name":"mudhu","city":"vijayawada","name":"mudhu"}
>>> print(a)
{'name': 'mudhu', 'city': 'vijayawada'}
>>> len(a)
2
>>> a.count("name")
Traceback (most recent call last):
  File "<pyshell#239>", line 1, in <module>
    a.count("name")
AttributeError: 'dict' object has no attribute 'count'
