import random

player_name = ""
health = 100
score = 0
best_score = 0
items = []
ending = ""

def show_status():
    print("\nHealth:", health)
    print("\nScore:", score)
    print("\nItems:", items)

def get_number(max_number):
    while True:
        answer = input("> ")

        if answer.isdigit() and 1 <= int(answer) <= max_number:
            return int(answer)

        print("Invalid Choice. Type a number from 1 to", max_number)


def ask_riddle(question , correct_answer):
    print(question)
    for i in range (3):
        guess = input("Your answer: ").lower().strip()
        if guess == correct_answer:
            print("-----Correct-----Answer-----")
            return True
        else:
            print("Wrong Answer---- Sad Sad")    
            print("\nTries Left : ", 2-i)
            return False 

def level_1():
    global health , score 
    print("\n----- Level 1 : The Cell -----")
    print("You wake up in a stone cell. You see a bed, a window and a door")

    searched_bed = False
    looked_window = False 
    looked_shelf = False 

    while true :
        show_status()
        print("1. Search the bed")
        print("2. Look out the window")
        print ("3. Check the shelf")
        choice = get_number(4)          

        if choice == 1  :   
            if searched_bed : 
                print("There is nothing else here!! Meowww Mrpppp")

            else: 
                searched_bed = True 
                items.append("Key")    
                score+=10
                print("You found the rusty key!! ")
                print("You are getting +10 Points!! Mrppp Meowww")

        elif choice == 2 : 
            if looked_window:
                print("You only see the dark forest.")        
            else: 
                looked_window = True    
                score+=5
                print("You see a note on the window : 'A piano has keys but cannot open locks.'")
                print("You are getting +5 Points!!")

        elif choice == 3 : 
            if looked_shelf :
                print("The shelf is empty now.")

            else: 
                looked_shelf = True 
                items.append("lantern")
                score+=5
                print("You found the old lantern")

        else: 
            if "key" not in items :
                print("The door is locked. You need a key")

            else:
                print("The Key fits, but the lock has a riddle")  

                if ask_riddle("What has keys but cannot open locks?" "piano"):
                    score+=20
                    print("The door opens")
                    print("+20 Score Added")

                else : 
                    health = health - 20    
                    print("You break the lock and hurt your hand(-20 health)")
                return True    


def level_2():
    global health , score 
    print("\n----- Level 2 : The corridor-----")
    print("You are in a long corridor with three rooms and some stairs.")

    library_done = False 
    kitchen_done = False
    armory_done = False
    cellar_done = False


    while True:
        show_status()
        print("1. Go into the library")
        print("2. Go into the kitchen")
        print("3. Go into the armory")
        print("4. Go into the dark cellar")
        print("5. Go down the stairs")
        choice = get_number(5)

        if choice == 1 :  
            if library_done:
                print("You already tried the library")

            else: 
                library_done = True 
                if ask_riddle("A Magic books asks ; What is 7 * 8", "56"):     
                    score+=15
                    print("The book gives you the gold coin. (+15 in Score)")

                else:
                    print("The book closes. You are getting nothing!!! So sorry")    

        elif choice == 2 : 

            if kitchen_done:

                print("The pot is empty now..") 

            else : 

                kitchen_done = True            
                print("There is a pot of strange stew.")
                print("1. Eat it")
                print("2. Leave it")

                if get_number(2) == 1 :

                    if random.randint(1 , 2) == 1 : 

                        health+=20
                        if health == 100:
                            health = 100

                    else : 
                        health = health - 15        
                        print("It was poisoned! (-15 health)")
                        print("SON")


        elif choice == 3 : 
            if armory_done:
                print(" You already took something ")

            else:
                armory_done = True    
                print("You can only carry one thing")
                print("1. Take the sword ")
                print("2. Take the shield")
                if get_number(2) == 1 :
                    items.append("sword")
                else: 
                    items.append("shield")   

                score+=10     
                print("You take it (+10 score)")
                if random.randint(1, 2) == 1:
                    health = health + 30

                    if health > 100:
                        health = 100
                    print("+30 points")

        elif choice == 4 :             
            if cellar_done:


                print("The celler is empty now ")

            elif "lantern" not in items:    

                  
                  print("The cellar is too dark to enter. You need a light.")
            else:
                cellar_done = True
                print("Your lantern shows a small chest!")

                if random.randint(1, 2) == 1:

                    health = health + 30
                    if health > 100:


                        health = 100
                    print("It has a healing potion! (+30 health)")
                else:

                    score = score + 20

                    print("It is full of gold! (+20 score)")
        else:
            return True

        if health <= 0:
            return False 

                          



                


              










    