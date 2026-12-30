import random

computer = random.choice([1,-1,0])
youstr = input("choose your choice:")
youdict = {"s" :1 , "w":-1 , "g":0}
reversedict = {1: "snake" , -1 : "water" , 0 : "gun"}

you = youdict[youstr]

print(f"you choose: {reversedict[you]}\ncomputer choose: {reversedict[computer]}")

if(computer==you):
    print("its a draw")

else:

    if(computer==1 and you==-1):   #2
        print("you lose")

    elif(computer==-1 and you==0):  #-1
        print("you lose")

    elif(computer==0 and you==1):   #-1
        print("you lose")

    elif(computer==-1 and you==1):  #-2
         print("you win")

    elif(computer==0 and you==-1):   #1
        print("you win")

    elif(computer==1 and you==0):  #1
        print("you win")

    else:
        print("something went wrong!")
