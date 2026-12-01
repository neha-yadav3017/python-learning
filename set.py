# SETS = Sets do not store duplicates values.
# sets are unodered. 
# sets are written using curly braces{}

# EXAMPLES:-

# my_set = {1,2,4,5,4,3,2,5,}
# print(my_set)

# Creating a set from a list (duplicates are automatically removed)

# s= "udaipur"
# my_set = set(s)
# print(my_set)

# {u,d,a,i,p,u,r}

# s = "yatendra yadav"
# my_set =set(s)
# print(my_set)

# {'t', 'r', 'v', ' ', 'n', 'd', 'a', 'y', 'e'}


# s = (1, 3, 4, 5, 6,7,8,9,3,2,4,5,6,1, 4)
# my_set = set(s)
# print(my_set)

# {1, 2, 3, 4, 5, 6, 7, 8, 9}











































# EMPTY SET :-
# empty_set=set()
# print(empty_set)

# ADD :-
# my_set = {10,20,30,40}
# my_set.add(90)
# print(my_set)

# UPDATE SET

# my_set.update ([23,45,67,89])
# print (my_set)

# REMOVE ELEMENT
# my_set.remove(23)
# print(my_set)

# # DISCARD ELEMENT
# my_set.discard(20)
# print(my_set)

# SET OPERATIONS 
# 1.union:- combines all  unique elements.

# 2. difference:- returns elemnts from first sets.

# 3.intersection:- returns common elements only.

# 4.symmetric difference :- returns none common elements from both sides

# a = {1,2,3,4,5}
# b = {3,4,5,6,7}

# print(a.union(b))
# print(a.difference(b))
# print(a.intersection(b))
# print(a.symmetric_difference(b))


# MEMBERSHIP OPERATORS:-
# check wheather an element exit in a set.

# in-chevk if an elements exits.
# not in - checks if an element does not exit.

# my_set = {( 10,20,30,40,50,50,60)}

# print(20 in my_set)
# print(90 in my_set)

# print ( 50 not in my_set)
# print(10 not in my_set)

# ISSSUBSET();-
# IF CHECK WHEATER ALL ELMENTS OF ONE SET ARE PRESENT IN ANOTHER SETS:-

# a = { 10,20,30,4,5}
# b = {10,20,90,90,70,60,5}

# print(a.issubset(b))

# a= {1,2,3,4,5,6}
# b = {1,2,3,4,5,6,7,8}
# print(a.issubset(b))

# ISSUPERSET:-
# IF check wheather one sets contains all elemt of another elements.

# a = {10,20,30,40,50}
# b = {10,20,30}
# print(a.issuperset(b))

# ISDISJOINT:-
# IF CHECKS WHEATHER TWO SETS ELEMNT HAVE NO COMMON ELEMENTS.

# a = { 10,20,30}
# b = {70,40,50}

# print(a.isdisjoint(b))

# FROZEN SET :-

# a set that cannot changed after creation .

# my_set = frozenset([10,20,30,40])
# print(my_set)

# my_set.add(60)

