#write a program to display a/b where a and b are integers. If b=0 display infinite by handling the zeroDivison eroor
try:
    a=int(print("enter :"))
    b= int(input("enter b:"))
    print(a/b)
except ZeroDivisionError as v:
    print("infinite")