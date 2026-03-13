f=open("file.txt") #step 1 open file
data=f.read()  # read or wite file in varialbe
print(data)
f.close()
st="hey rahul you are amazing"

f= open("file.txt","w")
f.write (st)
take=f.read()
print(take)
f.close()

