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






    