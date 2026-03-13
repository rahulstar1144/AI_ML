#* * *
#*   *
#* * *
n= 3
for k in range(n):
    for m in range(n):
        if (k==1 and m==1):
            print("  " , end=" ")
            continue
        print(" * " ,end="" )  
    print()  
        