# def ab(a,b=8):
#     print(a*b)



# 1) Write a function that takes two numbers and returns their sum.

# def sum(a,b):
#     print("the sum is ", a+b)

# sum(4,6)


# 2) Write a function that checks if a number is even or odd.

# def check(n):
#     if n%2 == 0:
#         print("number is even ")
#     else:
#         print("number is odd ")

# check(int(input("enter the number : ")))



# 3) Create a function with a default argument for country = "India" and print a message.


# def country(name,country='india'):
#     print("my name is  ",name)
#     print("my country is ",country )
# country('dipak')






# 4) Function to accept any number of numbers and return their average using *args

# def average(a,b,c,):
#     avg=(1+b+c)/3
#     print("the average is : ", avg)
# average(3,5,6)   
    
        


# 5) Function that prints details about a student using **kwargs

def student_details(name,std,area,age):
        print(name,std,area,age)


student_details('dipak,10,'koyali',15)        


# # 6) Function that takes a string and returns it in uppercase
# def uppercase(text):
#     return text.upper()

# print(uppercase("i am king"))


# # 7) Function that calculates factorial using a loop
# def factorial(n):
#     result = 1
#     for i in range(1, n + 1):
#         result *= i
#     return result

# print("Factorial of 5:", factorial(5))
