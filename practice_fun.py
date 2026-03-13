#write a aprogram to conc=ver celcius to frenheight
# def convert(n):
#     d=(n*9/5)+32
#     return(d)

# c=int(input("enter the temperature :"))
# print(convert(c))


#program to add sum of first 10 natural numbers
def sum(n):
    if (n == 0):
        return 0
   
    s = n + sum(n-1)  # assign first
    return s           # then return

print(sum(8))  