from random import randint

class Train:
    def __init__(self, trainNo):
        self.trainNo = trainNo

    def book(self, fro, to):
        print(f"Ticket is booked in train no: {self.trainNo} from {fro} to {to}")

    def getStatus(self):
        print(f"Train no: {self.trainNo} is running on time")

    def getFare(self, fro, to):
        fare = randint(222, 5555)
        print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is {fare}")


# Create object
t = Train(12399)

# Menu using while loop
while True:
    print("\n1. Book Ticket")
    print("2. Check Status")
    print("3. Check Fare")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        fro = input("Enter starting station: ")
        to = input("Enter destination station: ")
        t.book(fro, to)

    elif choice == 2:
        t.getStatus()

    elif choice == 3:
        fro = input("Enter starting station: ")
        to = input("Enter destination station: ")
        t.getFare(fro, to)

    elif choice == 4:
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")