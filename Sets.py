s=set ()#it will create an empty sets
#don't use d={ } as it will create an empty dictionary insted of sets
sets={1,3,4}
#methods of sets
print(sets)
sets2={1,1,1,1,4,5,"harry","amar"}#note that repeted values are printed onlu on
print(sets2)
s3=sets.union(sets2)
s4=sets.intersection(s3)
print(s3)
