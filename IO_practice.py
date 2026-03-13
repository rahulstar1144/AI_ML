import random
def game():
    print("you are plaing the game")
    score=random.randint(1,62)
    #fetch this hiscore
    with open("hiscore.txt") as f:  #another way to open a file open a file as f
        hiscore=f.read()
        if(hiscore!=""):
            hiscore=int(hiscore)
        else:
            hiscore=0
    print(f"your score is : {score}")
    if(score>hiscore):
        #write this hiscore to hte file
        with open("hiscore.txt","w") as f:   '''f = open("hiscore.txt","w")
                                              f.write("100")
                                               f.close()'''
        f.write(hiscore)

        return score
game()
