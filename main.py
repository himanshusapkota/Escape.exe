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

            
           
        