#write a program to display a/b where a and b are integers. If b=0 display infinite by handling the zeroDivison eroor
try:
    a=int(input("enter :"))
    b= int(input("enter b:"))
    print(a/b)
except ZeroDivisionError as v:
    print("infinite")


#########this is excet
# Exception  ← GRANDFATHER (base class)
#     │
#     ├── ArithmeticError  ← parent
#     │       └── ZeroDivisionError  ← child
#     │
#     ├── ValueError  ← child
#     ├── TypeError   ← child
#     ├── NameError   ← child
#     └── YOUR OWN custom errors ← child