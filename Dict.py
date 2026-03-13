d={}#this is empty dixctionary
marks={
    "harry":100,
    "aman":200,
    "ram":300,

}
print(marks.items()) # it will pirnt the whole dictionary
print (marks.keys())
print(marks.values())
marks.update({"renuka": 100})
print(marks.items())
print(marks.get("harry2"))#return none
print(marks["harry2"])#return error
