'''

INF360 - Programming in Python

Final Project

I, Lana Enderby, affirm that the work submitted for this assignment is entirely my own. I have not engaged in 
any form of academic dishonesty, including but not limited to cheating, plagiarism, or the use of unauthorized 
materials. This includes, but is not limited to, the use of resources such as Chegg, MyCourseHero, StackOverflow, 
ChatGPT, or other AI assistants, except where explicitly permitted by the instructor. I have neither provided nor 
received unauthorized assistance and have accurately cited all sources in adherence to academic standards. I understand 
that failing to comply with this integrity statement may result in consequences, including disciplinary actions as 
determined by my course instructor and outlined in institutional policies. By signing this statement, I acknowledge my 
commitment to upholding the principles of academic integrity.

'''

#This program contains all of the dictionaries and helper functions for LanaEnderbyFinal Project

import time, sys, random


#Class for the different regions in the game
class Region:
    def __init__(self, name, place, food, monster, weapon):
        self.name = name
        self.place = place
        self.food = food
        self.monster = monster
        self.weapon = weapon


#Dictionary for current resources
resources = {
    "rupees": 0,
    "food": ["none yet..."],
    "swords": ["none yet..."],
    "hearts": 3,
}

#Display resources
def displayResources(dictionary):
    print("\n====================")
    print("RESOURCES:")
    for item, description in dictionary.items():
        if isinstance(description, list):
            description = ", ".join(description)
        print(f"{item}: {description}")

#Title Screen function - parameter is a string
def titleScreen(beginOrContinue):
    while True:
        print("\n====================")
        print(f"OPTIONS: \n1) {beginOrContinue} GAME \n2) DISPLAY RESOURCES \n3) QUIT\n")
        userOption = input("ENTER A NUMBER TO SELECT AN OPTION: ")
        if userOption == "1":
            print(f"\nTHE ADVENTURE {beginOrContinue}S...")
            time.sleep(3)
            break
        elif userOption == "2":
            displayResources(resources)
        elif userOption == "3":
            sys.exit()

#Fighting the monster function - parameter is a string
def fightMonster(monster):
    monsterHealth = 10
    while monsterHealth > 0:
        print(f'\n{monster} Health: {monsterHealth} \nYour Health: {resources["hearts"]}')
        time.sleep(3)

#If the user's hearts reach 1 before the monster is defeated they lose
        while True:
            if resources["hearts"] == 1:
                print("\nYou are wounded too badly and must retreat.")
                break
            else:
                print("\nChose your sword attack: \n1) Horizontal Strike \n2) Thrust \n3) Jump Strike")
                swordAttack = input("Enter a number to attack: ")
                if swordAttack == "1":
                    monsterHealth -= 3
                    break
                elif swordAttack == "2":
                    monsterHealth -= 5
                    break
                elif swordAttack == "3":
                    monsterHealth -= 8
                    break
            resources["hearts"] -= 1 #Updates the user's hearts
    if monsterHealth <= 0:
        resources["hearts"] = 4 #Updates the user's hearts
        print(f"\nYou defeated the {monster}! Huzzah!")
        time.sleep(3)
        print(f"You gained 1 heart. Your heart container is refilled.")
        print(f'Hearts - {resources["hearts"]}')
        time.sleep(3)


#Dodging the monster's attacks function - parameter is a string
def dodgeMonster(monster):

#Uses the random module to randomly pick a direction for the monster to throw the boulder to
    dodgeDecisionList = ["right", "left"]
    monsterAttack = random.randint(0, 1)
    attackDirection = dodgeDecisionList[monsterAttack]

    print(f"\nThere is no shame in running away, especially from a {monster}.")
    time.sleep(3)
    print(f"\nOh no! The {monster} is thowing a huge boulder at you! You have to dodge it!")
    while True:
        print("\nPick the direction you will jump to: \n1) Right \n2) Left")
        dodgeDecision = input("Enter a number to dodge the boulder: ")
        if dodgeDecision == "1":
            dodgeDecision = "right"
            break
        elif dodgeDecision == "2":
            dodgeDecision = "left"
            break
    if dodgeDecision == attackDirection:
        print(f"\nThe {monster} threw the boulder to the {attackDirection}. \nYou lose 1 heart")
        resources["hearts"] -= 1
    else:
        print(f"\nThe {monster} threw the boulder in the other direction! Huzzah!")
    time.sleep(3)

