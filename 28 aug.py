# tuple and sets

# tup1 = (10,20,30)
# print(tup1[0:2])



# tuple= (10,20,30,40 ,30,40,50,)
# print(tuple.count(30))
# print(tuple.index(40))




# sets
# Sets are unordered collections of unique elements.
# They are defined using curly braces {} or the set() function.



# set1 = {'neel','yuvraj','kishan','chintal','pratik','satis','yash','kishan','dipak','praatik','yash'}
# print(set1)

# empty_set = set()
# print(type(empty_set))




# set1 = {'neel','yuvraj','kishan','chintal','pratik','satis','yash','kishan','dipak','praatik','yash'}
# set2 = {'pranay','pratik','neel','chintal','satis','yash','sidd','sagar','pappu'}
# new_set = print(set1.union(set2))

# print(new_set)



# set1 = {'neel','yuvraj','kishan','chintal','pratik','satis','yash','kishan','dipak','praatik','yash'}
# set2 = {'pranay','pratik','neel','chintal','satis','yash','sidd','sagar','pappu'}

# # new_set = print(set1.union(set2))
# # print(new_set)

# print(set1.union(set2))      
# print(set1.intersection(set2))




# # 1) Create a tuple of 5 numbers and print the second and fourth elements.

# numbers = (10, 20, 30, 40, 50)
# # print(numbers[1])
# # print(numbers[3])


# print( numbers[1])   # index 1 → 20
# print( numbers[3])   # index 3 → 40




# # 2) Count how many times number 2 appears in the tuple (2, 3, 2, 5, 2, 8).

# t = (2, 3, 2, 5, 2, 8)
# count_2 = t.count(2)
# print("Number 2 appears", count_2, "times")





# # 3) Create a set with numbers 10 to 50. Add number 60 and remove number 30.

# set = {10,20,30,40,50,}
# set.add(60)
# set.remove(30)
# print(set)


# # 4) Given two sets:

# set_a = {1, 2, 3, 4}
# set_b = {3, 4, 5, 6}
# # Find the union and intersection.





# set_a = {1, 2, 3, 4}
# set_b = {3, 4, 5, 6}

# print("Union:", set_a | set_b)          # {1, 2, 3, 4, 5, 6}
# print("Intersection:", set_a & set_b)  # {3, 4}


# # 5) Take a list with duplicate values and convert it into a set to remove duplicates.


# my_list = [1, 2, 2, 3, 4, 4, 5]
# unique_set = set(my_list)
# print("Unique values:", unique_set)




# # 6) Try modifying a tuple and observe the error message (to understand immutability).



# t = (1, 2, 3)
# t[0] = 10   # This will raise an error


# type chacking

# thistuple = ("apple",) 
# print(type(thistuple)) 


# Update Tuples 


# x = ("apple", "banana", "cherry") 
# y = list(x) 
# y[1] = "kiwi" 
# x = tuple(y) 
# print(x) 


# remov item

# thistuple = ("apple", "banana", "cherry") 
# y = list(thistuple) 
# y.remove("apple") 
# thistuple = tuple(y) 
# print(thistuple)

# fruits = ("apple", "banana", "cherry", "strawberry", "raspberry") 
# (green, yellow, *red) = fruits 
# print(green) 
# print(yellow) 
# print(red) 



# Join Two Tuples 


# tuple1 = ("adipak", "ranvir" , "ravi") 
# tuple2 = (1, 2, 3) 
# tuple3 = tuple1 + tuple2 
# print(tuple3)


# fruits = ("apple", "banana", "cherry") 
# mytuple = fruits * 3
# print(mytuple) 


