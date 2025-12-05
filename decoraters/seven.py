try:
    a=int(input("enter first number:"))
    b=int(input("enter second number:"))
    print(a/b)
except ValueError as ve:

  print(ve)

except ZeroDivisionError as err:
  print(err)

print("good morning")