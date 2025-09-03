# start with lambda


# add = lambda x, y: x + y
# print(add(4, 6))

# square = lambda x: x * x
# print(square(6))



# map() 


# nums = [11,12,13,14,15]
# squares = list(map(lambda x: x**2, nums))
# print(squares)




# names = ["yash", "neel", "pratik"]
# capitalized = list(map(str.title, names))
# print(capitalized)



# filter()
# nums = [12,34,56,55,33,24]
# even = list(filter(lambda x: x % 2 == 0, nums))
# print(even)



# words = ["apple", "banana", "kiwi", "plum"]
# short = list(filter(lambda w: len(w) <= 4, words))
# print(short)



# reduce() 

from functools import reduce
nums = [3,4,5,6,7]
product = reduce(lambda x, y: x * y, nums)
print(product)


words = ["Python", "is", "best for all works"]
sentence = reduce(lambda a, b: a + " " + b, words)
print(sentence)



# from functools import reduce

# # 1) Use lambda to create a function that multiplies a number by 3
# multiply_by_3 = lambda x: x * 3
# print("1) Multiply by 3:", multiply_by_3(5))  # Example: 15


# # 2) Given a list of numbers, use map() with lambda to get their cubes
# nums = [1, 2, 3, 4, 5]
# cubes = list(map(lambda x: x**3, nums))
# print("2) Cubes:", cubes)  # [1, 8, 27, 64, 125]


# # 3) Use filter() to select names that start with 'A'
# names = ["Alice", "Bob", "Arjun", "Ravi", "Anita"]
# a_names = list(filter(lambda name: name.startswith("A"), names))
# print("3) Names starting with A:", a_names)  # ['Alice', 'Arjun', 'Anita']


# # 4) Use reduce() to find the maximum number in a list
# numbers = [10, 45, 2, 99, 67]
# maximum = reduce(lambda a, b: a if a > b else b, numbers)
# print("4) Maximum number:", maximum)  # 99


# # 5) Program that filters words longer than 5 characters
# words = ["hello", "python", "world", "amazing", "AI"]
# long_words = list(filter(lambda w: len(w) > 5, words))
# print("5) Words longer than 5 chars:", long_words)  # ['python', 'amazing']


# # 6) Pipeline: square → filter even → sum
# nums = [1, 2, 3, 4, 5]
# result = reduce(
#     lambda a, b: a + b,
#     filter(
#         lambda x: x % 2 == 0,
#         map(lambda x: x**2, nums)
#     )
# )
# print("6) Pipeline result:", result)  # Expected: 20





x = lambda a: a + 10 
print(x(5)) 
x = lambda a, b: a * b 
print(x(5, 6)) 
def myfunc(n): 
  return lambda a : a * n 

mydoubler = myfunc(2) 
print(mydoubler(11)) 