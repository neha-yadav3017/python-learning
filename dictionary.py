# dictionary :- 

# 1. what is a  dictionary.


# A dictionary in Python is a built-in data type that stores data in the form of key-value pairs.
# - Each key is unique.
# - Values can be of any data type.
# - Dictionary is mutable (we can change, add or remove elements).
# - Dictionary is written using curly brackets {}.


# dictionary syntax :-

# dictionary_name = {
#     "key1": "value1",
#     "key2": "value2"
# }


# EXAMPLES :-


# student = {
#     "name": "neha yadav",
#     "age": 18,
#     "city": "mathura"
# }

# print(student)



# student = {
#     "name": "neha",
#     "city": "jaipur",
#     "age" : 18,
#     "course":"python",

# }

# print(student)

# Accessing Dictionary Elements:-

# We can access values using their keys.

# student = {
#     "name": "neha yadav",
#     "age": 18
# }

# print(student["name"])
# print(student["age"])





# data = {
#     1: "Mohan",
#     2: 30,
#     3: "New York",
#     3: "test"
# }
# print(data)





# Accessing Values
# a = {"name": "Berlin", "age": 30, "city": "Berlin", "roll_number": 30}
# print( a[ "city" ] )




# a = [ 1, [ 2, 3] ]
# print(a[1][0])




# a = {
#     "name": "Mohan",
#     "age": 30,
#     "city": "New York",
#     "data1": { 
#         "level": "Advanced",
#         "data2": [ 1, 2, 3, 4, 5, { "data3": "dummy_value" } ]
#     }
# }

# print(a["data1"])
# print(a["data1"]["level"])
# print(a["data1"]["data2"])
# print(a["data1"]["data2"][-1])
# print(a["data1"]["data2"][-1][ "data3" ])
# print(a["data1"]["data2"][-1][ "data3" ][-1])





# Adding and Updating the Data

# a = {"name": "Berlin", "age": 30, "city": "Berlin", "roll_number": 30}

# a["name"] = "Rohit"

# print(a)



# a["mob"] = "5544332212"
# print(a)




# a = {
#     "name": "Mohan",
#     "age": 30,
#     "city": "New York",
#     "data1": { 
#         "level": "Advanced",
#         "data2": [ 1, 2, 3, 4, 5, { "data3": "dummy_value" } ]
#     }
# }

# data = [ 1, 2, 3, 4, 5, { "data3": "dummy_value" } ][-1]["data3"]

# print(data)

# print(len(data))



 # A dictionary with mixed key types (valid because all are immutable and unique)
# mixed_keys_dict = {
#     "name": "Bob",
#     1: "one",
#     3.14: "pi",
#     (1, 2): "tuple key"
# }
# print(mixed_keys_dict)



# Creating a dictionary using the dict() constructor 
# Note If you are using the dict method you can only pass the strings as key
# student = dict(
#     name="Charlie",
#     id=101,
#     grade="A"
# )
# print(student)




 # A dictionary with mixed key types (valid because all are immutable and unique)
# mixed_keys_dict = {
#     "name": "Bob",
#     1: "one",
#     3.14: "pi",
#     (1, 2): "tuple key"
# }
# print(mixed_keys_dict)

# Creating a dictionary using the dict() constructor 
# Note If you are using the dict method you can only pass the strings as key
# student = dict(
#     name="Charlie",
#     id=101,
#     grade="A"
# )
# print(student)



# profile = {
#     "name": "neha yadav",
#     "age": 18,
#     "gender": "female"
# }

# Membership (checks for key  )

# print(18 in profile)

# print('diviyaaa' in profile )

# print("female" in profile)

# print("gender" in profile)

# print("age" in profile)

# print("name" in profile)


# DICTIONARY METHODS


# d1 = {"a": 1, "b": 2}
# d2 = {"b": 3, "c": 4}

# a = [1, 2]
# b = [3, 4]

# print( a + b )
# print( a )
# print( b )

# print( d1 + d2 ) #x
# print( d1 * 4 ) #x


# CLEAR:-
# remove all items from the dictionary

# students = {"neha","jaipur","age",18 }
# students.clear()
# print(students)



# copy():-

# Definition: It returns a copy of the dictionary.

# x = {"name": "Rahul", "age": 22}

# new_student = x.copy()

# print(new_student)


# FORMKEYS:-

# It creates a new dictionary with specified keys and the same values


# keys = ("name", "age", "city")

# student = dict.fromkeys(keys, "Unknown")

# print(student)



# GET:-

# Definition: It returns the value of the specified key.

# student = {"name": "Rahul", "age": 22}

# print(student.get("name"))


# ITEMS()

# Definition: It returns all dictionary items as key-value pairs.

# X = {"name": "NEHA", "age": 18}

# print(X.items())




# print(dir(" "))
# print(dir([]))
# print(dir({}))
# print(dir(()))



# DICTIONARY :-


# WITH LOOPS:-


# Iterate through a dictionary and print all its keys.

# student = {
#     "name": "neha",
#     "city": "jaipur",
#     "age" : 18,
#     "course":"python",

# }


# for key in student :
#     print(key)




# Iterate through a dictionary and print all its values.

# student = {
#     "name": "shivii",
#     "city": "mathura",
#     "age" : 18,
#     "course":"bca",

# }

# for values in student.values() :
#     print(values)



# Print both keys and values side-by-side using a loop.


# data = {
#     1: "Mohan",
#     2: 30,
#     3: "New York",
#     4: "test"
# }
# print(data)


# for keys, values in data . items ():
#     print(keys, ":",values)
    


# Given items and prices, calculate total cost of all items using a loop.

# items = {
#     "apple":30,
#     "banana":70,
#     "grapes":130,
#     "mango":30

# }

# total = 0
# for price in items . values ():
#     total =total + price

#     print( total)


# Create a dictionary where keys are 1–5 and values are squares using a while loop.


# squares = {}

# i = 1

# while i <= 5:

#     squares [i] = i*i

#     i += 1

#     print(squares)


# filter out items where the value is an even number into a new dictionary.

# numbers = {
#     "a":10,
#     "b":65,
#     "c":75,
#     "d":20,
#     "e":37
# }

# even_numbers = {}

# for key, value in numbers.items():
#     if value % 2 == 0:
#         even_numbers[key] = value

#         print(even_numbers)
    


# Find the key with the highest value using a loop.

# markssss = {
#     "neha": 85,
#     "traptii": 92,
#     "Priya": 78,
#     "Riya": 95
# }

# max_value = 0
# max_key = ""

# for key, value in markssss.items():
#     if value > max_value:
#         max_value = value
#         max_key = key

# print("Highest key:", max_key)
# print("Highest value:", max_value)


# Swap keys and values using a loop.


# my_dict = {
#     "name": "Diya",
#     "age": 16,
#     "city": "mathura"
# }

# new_dict = {}

# for key, value in my_dict.items():
#     new_dict[value] = key

# print(new_dict)



# Merge two dictionaries manually using a loop.

# dict1 = {"a": 10, "b": 20}
# dict2 = {"c": 30, "d": 40}

# new_dict = {}

# for key, value in dict1.items():
#     new_dict[key] = value

# for key, value in dict2.items():
#     new_dict[key] = value

# print(new_dict)





# WITHOUT LOOPS:-


# How do you access a value safely without causing a KeyError?

# s = {"name": "Rahul", "age": 22}

# print(s.get("name"))
# print(s.get("marks"))





# How do you find the total number of key-value pairs?

# Y = {"name": "Rahul", "age": 22, "city": "Jaipur"}

# print(len(Y))





# How do you add or update a key-value pair?
    
# student = {"name": "Rahul", "age": 22}

# student["city"] = "Jaipur"
# student["age"] = 25

# print(student)




# How do you remove a key and return its value at the same time?


# student = {"name": "Rahul", "age": 22}

# result = student.pop("age")

# print(result)
# print(student)






# How do you clear all items from a dictionary?

# student = {"name": "Rahul", "age": 22}

# student.clear()

# print(student)