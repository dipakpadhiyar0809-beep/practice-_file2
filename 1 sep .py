# while loop

# count = 1
# while count <= 5:
#     print('Count:', count)
#     count += 1


# for loop
# fruits = ['apple', 'banana', 'cherry']
# for fruit in fruits:
#     print(fruit)



# rang ()



# for i in range(5):
#     print(i)   # 0 to 4

# for i in range(1, 6):
#     print(i)   # 1 to 5

# for i in range(0, 10, 3):
#     print(i)   # even numbers 0 to 8


# nested loop



# for i in range(1, 5):
#     for j in range(1, 4):
#         print(f'{i},{j}', end=' ')
#     print()



# for i in range(1, 5):
#     for j in range(1, 4):
#         print(f'{i},{j}', end=' ')
#     print()


# Dictionaries 


# student = {'name': 'yash', 'age': 12, 'grade': 'B'}
# print(student)




# You can access, add, update, and delete values using keys.


# student = {'name': 'neel', 'age': 13}
# print(student['name'])            # Access
# student['grade'] = 'A'            # Add
# student['age'] = 22       
# student['city']= 'vadodara'      # Update


# del student['grade']
# print(student)



# Common dictionary methods:



# d = {'a': 1, 'b': 2, 'c': 3}
# print(d.get('b'))          # Safer access
# print(d.keys())            # All keys
# print(d.values())          # All values
# print(d.items())           # All key-value pairs
# print(d.pop('c'))          # Remove and return value
# print(d)




# You can store dictionaries inside dictionaries.


# students = {
#     '101': {'name': 'Alice', 'grade': 'A'},
#     '102': {'name': 'Bob', 'grade': 'B'}
# }
# print(students['101']['name'])

# emp = {
#     '201':{'name': 'yash','grade':'B'},
#     '202':{'name': 'neel','grade':'a'}
# }

# print(emp['201']['name'])
# print(emp['202']['name'])


# 1) Create a dictionary with keys: 'brand', 'model', 'year'. Print each value.
car = {
    "brand": "Toyota",
    "model": "Corolla",
    "year": 2020
}
print(car["brand"])
print(car["model"])
print(car["year"])

# 2) Add a new key 'color' to the dictionary and update the value of 'year'.
car["color"] = "Red"
car["year"] = 2023
print(car)

# 3) Delete the key 'model' and print the updated dictionary.
del car["model"]
print(car)

# 4) Use get() to access a key that doesn't exist. Provide a default value.
print(car.get("price", "Not Available"))

# 5) Create a nested dictionary for 2 students and print the grade of the second student.
students = {
    "student1": {"name": "Amit", "grade": "A"},
    "student2": {"name": "Ravi", "grade": "B"}
}
print(students["student2"]["grade"])

# 6) Loop through a dictionary and print all keys and values line by line.
for key, value in car.items():
    print(key, ":", value)

# 7) Use pop() to remove an element and print the remaining dictionary.
car.pop("color")
print(car)

# 8) Create a dictionary from two lists: one of keys and one of values.
keys = ["name", "age", "city"]
values = ["Dipak", 25, "Vadodara"]
person = dict(zip(keys, values))
print(person)
