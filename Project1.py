'''1 for snake(s) 
-1 for water(w)
 0 for gun(g)'''
import random
computer =random.choice([1,-1.0])
youstring= input(" enter your choice :")
dict={"s":1, "w":-1, "g": 0}
dict2={1:"snake", -1:"water",  0:"gun"}

you = dict[youstring]
print (f"Your choice is {dict[youstring]}, {dict2[dict[youstring]]}")
if (computer==you ):
    print("game is drawn")
else:
     if(computer==-1 and you==1):
      print("You loose")
     elif(computer==-1 and you==0):
      print("You loose")
     elif(computer==1 and you==-1):
      print("You won")
     elif(computer==1 and you==0):
      print("You won")
     elif(computer==0 and you==1):
      print("You loose")
     elif(computer==0 and you==-1):
      print("You won")
     else:
       print("wrong input")




    
