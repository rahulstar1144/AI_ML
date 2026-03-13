import random
n= random.randint(1,100)
a=-1
guesses=1

a = int (input("Guess the number between(1 to 100) :"))
while (a!=n):
     guesses+=1

     if (a>n):
          print("Enter lower number !!")
          a = int (input("Guess the number again :"))
     else :
      print("Higher number please. " )
      a = int (input("Guess the number again:" ))

print(f"You have entered the correct number in {guesses} guesses!!! ")