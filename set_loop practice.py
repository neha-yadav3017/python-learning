# with loop questions sets :-

# USING BY FOR LOOP :-

# Write a program to iterate through a set and print each element multiplied by 10.
# a = { 1, 2, 3, 4, 5 }
# for x in a:
#     print( x * 10 )

# Write a program to find the sum of all numbers in a set using a for loop.

# a = { 10, 20 ,30 , 40, }
# total = 0
# for x in a:
#     total = total + x
#     print (total)

# a set of strings, use a loop to count how many elements have length greater than 4.

# a = {"apple", "cat","banana", "orange" "donkey", "rat","monkey"}
# count = 0
# for x in a:
#     if len(x) > 4:
#         count=count=x
#         print(count)

# a program to filter out all odd numbers into a new set using a loop.

# a = [1,2,3,4,5,6,7,8,9]
# odd = set()

# for x in a :
#     if x % 2 != 0 :
#         odd.add(x)
#         print(odd)

#  a list of sets, combine (union) all of them into a single set using a loop.

# s = [{1,2,3},{3,4,5},{5,6,7}]

# result = set ()
# for x in s :
#     result = result.union (x)
#     print(result)


# # WITHOUT LOOPS :-

# # How do you find the total number of unique elements inside a set?

# a = { 10,20,30,40,50,60,70,80}

# print(len(a))

# # Given two sets, how do you find elements common to both?

# a = { 1,2 ,3, 4, 5, 6}
# b = {45,67,45,67,89,3,4,2,5}

# print(a.intersection(b))


# #How do you add a single element and multiple elements at once?

# a =  { 23,45,67,89 }

# a.add(40)

# print(a)

# a.update([34,45,67])
# print(a)


# Given two sets, how do you get all unique elements from both combined?

# a = {2,3,1,4,5,6}
# b = { 3, 4, 5, 6, 7,}

# print(a.union(b))

# # How do you remove an element without raising an error if it doesn't exist

# s = {1,2,3,4,5}
# s.discard(40)

# print(s)

# How do you check if one set is a completely contained subset of another?

# a = {20,40}
# b = {20,30,40,50,60,70}

# print(a.issubset(b))

# How do you remove all elements to make a set empty?

# s = {1,2,3,4,5}
# s.clear()

# print(s)

# USING BY WHILE LOOP :-  

# Write a program to iterate through a set and print each element multiplied by 10.

# series = [2,3,4,5,6]

# i = 0

# while i < len (series):
#     print (series [i] *10 )
#     i = i + 1

# Write a program to find the sum of all numbers in a set using a while loop.

# s = { 10,20,30,40,50}

# total = 0
# lst = list(s)
# i = 0

# while i <len (lst):
#     total += lst[i]
#     i += 1

# print("sum=",total)


#  a set of strings, use a loop to count how many elements have length greater than 4.


# s = ("banana","apple","grapes","dog", "elephant", "cat","donkey")

# count = 0

# lst = list(s)
# i = 0

# while i < len(lst):
#     if len (lst[i]) > 4 :

#         count += 1

#     i += 1

# print('count=',count)

# a program to filter out all odd numbers into a new set using a loop.

s = { 1,2,3,4,5,6,7,8,9}

odd = set ()
lst = list (s)
i = 0

while i < len (lst):
    if lst[i] % 2 != 0:
      odd.add(lst[i])

i += 1
print(odd)



