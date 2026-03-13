def main():
    try:
        a=int(input("hey enter  a number"))
        print(a)
        return
    

    except Exception as e:
        print(e)
        return
    


    finally:
        print("hey I am of finally")#This line will be exceted even if try or except statemnt runs or Not
#It will be executed in all the cases


main()
