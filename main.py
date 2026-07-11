try:
   a=int(input("Enter a number: "))
   print("The value entered is",a)
except ValueError as ex:
   print("Exception is-",ex)
   
   
