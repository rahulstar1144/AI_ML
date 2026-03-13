class Employee:
    
    language="py"  #This is a class atribute as usual in other programing languages
    salary=1200000

    #creating a funtion i npytihon
    def getinfo(self):  #note while creating methods in python we need to pass self paramter to the methodseven if it does avccpet any paramter
        print(f"The laguage is {self.language}")


    @staticmethod  # ince this belong to the class but does not use object data
    def greet():
        print("namste ji")

    def __init__(self):  #thsi is dunder method it is autometicaly called at the time of object cretion
        print("I am creating an object")

harry=Employee()
harry.name="mohan"
harry.language="hindi"  #Since pyhton allows synamic attribute creation of instances.Here harry is an instantce and ita ttribute is name
print(harry.name,harry.language)

#Instance attribute takes prefernc over the calss atribute 
harry.getinfo()   