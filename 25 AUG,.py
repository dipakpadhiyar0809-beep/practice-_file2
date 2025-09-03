# <!-- 2) Ask the user to input age:
# - If age < 18 → print 'Minor'
# - If 18–59 → print 'Adult'
# - If 60+ → print 'Senior Citizen' -->


# age = int(input("enter a age : "))

# if age <=18:
#   print("minor")

# elif age>=18 and age<60:

#   print("adult")

# else:
#   print("senior xitizen")





# 3) Take a number from user and check:
# - Divisible by 3 and 5 → 'FizzBuzz'
# - Only by 3 → 'Fizz'
# - Only by 5 → 'Buzz'
# - Else → print the number



# num=int(input("enter number : " ))

# if num/3==0 and num/5==0 :
#    print ("the number is fizzBuzz ")

# if num/3==0 and num/5 !=0 :
#    print ("the number is fizz ")

# if num/5==0 and num/3 !=0 :
#    print ("the number is Buzz ")

# else:
#    print(num)






# 4) Input marks and print grade:
# - 90–100: A
# - 80–89: B
# - 70–79: C
# - 60–69: D
# - Below 60: F

# marks=int(input("entermarks : "))

# if marks<=60:
#     print("F")
# elif marks>60 and marks<70:
#     print("D")

# elif marks>=70 and marks<80:
#     print("c")

# elif marks>=80 and marks <90:
#     print("B")

# else :
#     print("a")




# practice program

# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#  print(x)


# for x in "banana":
#  print(x)


# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#  print(x)

#  if x == "banana":
#    break
# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#  if x == "banana":
#    break 
#  print(x)



# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#  if x == "banana":
#   continue
#  print(x)
# for x in range(6):
#  print(x)
# for x in range(2, 6):
#  print(x)
# for x in range(2, 30, 3):
#  print(x)
# for x in range(6):
#  print(x)
# else:
#  print("Finally finished!")
# for x in range(6):
#  if x == 3: break
#  print(x)
# else:
#  print("Finally finished!")
#If the loop breaks, the else block is not executed. 





# 5) Bonus: Create a login system with stored username and password. Ask for input, check, and print 'Welcome' or 'Access Denied'.





# rows = 5 
# for i in range(rows): 
#  for j in range(i+1): 
#   print("* ", end="") 
# print("\n") 




# n = 5 
# for i in range(0, n): 
#  for j in range(n-i): 
#    print("*", end=" ") 
# print() 



# NEW PATENRNS




# rows = 5 
 
# for i in range(rows): 
#     for j in range(i+1): 
#         print(j+1, end=" ") 
#     print("\n") 
 
# # 1 
# # 1 2 
# # 1 2 3 
# # 1 2 3 4 
# # 1 2 3 4 5 
 
 
# rows = 5 
 
# for i in range(rows, 0, -1): 
#     for j in range(0, i): 
#         print("* ", end=" ") 
     
#     print("\n") 





# for i in range(rows, 0, -1): 
#     for j in range(1, i+1): 
#         print(j, end=" ") 
     
#     print("\n") 
 
# # 1 2 3 4 5 
# # 1 2 3 4 
# # 1 2 3 
# # 1 2 
# # 1 



# rows = 5 
 
# for i in range(rows, 1, -1): 
#     for space in range(0, rows-i): 
#         print("  ", end="") 
#     for j in range(i, 2*i-1): 
#         print("* ", end="") 
#     for j in range(1, i-1): 
#         print("* ", end="") 
#     print() 
 
 
# # * * * * * * * * * 
# #   * * * * * * * 
# #     * * * * * 
# #       * * * 
# #         *






# a = 8 
# for i in range(0, 5): 
#     for j in range(0, a): 
#         print(end=" ") 
#     a = a - 2 
#     for j in range(0, i+1): 
#         print("* ", end="") 
#     print() 
 
#     * 
#    ** 
#   *** 
#  **** 
# ***** 
 
# for i in range(num): 
#     for j in range((num - i) - 1): 
#         print(end=" ") 
#     for j in range(i + 1): 
#         print("*", end=" ") 
#     print() 
 
#     *  
#    * *  
#   * * *  
#  * * * *  
# * * * * *



