i=5
while(i<10):
    print(i)
    i+=1



#for loop syntax
# for i in range (start, stop, step_size):

for i in range (0,700,4):
    print(i)


 #caseswhere there is no indexing like tuples 
t=(1,2,4,4,5,6,5)
for i in t:
    if (i==40):
        break
    if (i==7):
        continue
    print(i)
#you can also use else along with for loop to print the value after fininsing of for loop
else:
    print ("done")


# if you just wnat to initailize for and sont want to use it
# If you want to use other sttemnts after for without completing code within it then 
# You can use Pass

for i in range (100):
    pass
j=120
while(j>13):
    print (j)
    j-=1
     
