# filter() = filters elements from a list
#            based on a condition/function
#            keeps only elements where function returns TRUE


def divisible5(n):
    if(n%5==0):
        return True
    return False


a=[3445,5,7,89990,8765,5555,3456730]

f=list(filter(divisible5,a))

## filter(function, iterable)
#            ↑          ↑
#          condition  list/tuple/set
#           function   to filter from

# -->list() converts the filtered object into an actual list that you can print and use.
print(f)
