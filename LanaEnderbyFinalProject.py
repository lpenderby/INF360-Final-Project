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

#This program is command-line adventure game through the world of The Legend of Zelda

#Imports the modules
import time, sys 
import logging
logging.basicConfig(filename='LanaEnderbyFinalProjectLog.txt', 
                    level=logging.DEBUG, 
                    format= '%(asctime)s -  %(levelname)s -  %(message)s')

try:
    from LanaEnderbyFinalProjectHelperFile import *
    logging.debug('LanaEnderbyFinalProjectHelperFile.py loaded successfully')
except:
    print('LanaEnderbyFinalProjectHelperFile.py is missing! Program will now exit!')
    logging.critical("LanaEnderbyFinalProjectHelperFile.py is missing! Program will now exit!")
    sys.exit()

#Creates the location varible to store the users current location
location = ""

#Creates two new Region instances - one for Gerudo and one for Hebra
gerudo = Region("Gerudo", "Gerudo Town", "Hydromelons", "Molduga", "Scimitar")
hebra = Region("Hebra", "Rito Village", "Spicy Peppers", "Frost Talus", "Eagle Bow")

#Take the sword function
#First decision
def takeSword():
    time.sleep(3)
    while True:
        print("\nYou... \n1) Take the sword \n2) Refuse to help \n3) Options")
        choiceOne = input("Enter a number to move forward: ")
        if choiceOne == "1":
            resources["swords"].remove("none yet...") #Removes "none yet..."
            resources["swords"].append("Hylian Traveler's Sword") #Adds "Hylian Traveler's Sword"
            resources["rupees"] = 20 #Changes rupees item to 20
            resources["food"].remove("none yet...") #Removes "none yet..."
            resources["food"].append("Apples") #Adds "apples"
            print("\nYou take the sword. It is a Hylian Traveler's Sword.") 
            print("Your uncle hands you a map, apples, and 20 rupees. \nHe tells you to follow the directions on the map to deliver the sword. \nYou need to deliver the sword to Cado in Kakariko Village.")
            time.sleep(3)
            print("\nYou grab your horse, Epona, and start your journey to Kakariko village. \nAs you leave the village, the path breaks into two.")
            pickDirection() #Goes to the second decision
            break
        elif choiceOne == "2":
            resources["swords"].remove("none yet...") #Removes "none yet..."
            resources["swords"].append("Hylian Traveler's Sword") #Adds "Hylian Traveler's Sword"
            resources["rupees"] = 10 #Changes rupees item to 10
            resources["food"].remove("none yet...") #Removes "none yet..."
            resources["food"].append("Apples") #Adds "apples"
            print("\nYour uncle gives you the sword anyway. He is angry at you now. \nYou have no choice but to deliver the sword.")
            time.sleep(3)
            print("Oh well...")
            time.sleep(3)
            print("He also hands you a map, apples, and 10 rupees. \nThe map has directions to Cado in Kakariko Village. You're guessing that the map has the directions to deliver the sword.")
            time.sleep(3)
            print("You grab your horse, Epona, and start your journey to Kakariko village. \nAs you leave the village, the path breaks into two.")
            pickDirection() #Goes to the second decision
            break
        elif choiceOne == "3":
            titleScreen("CONTINUE")

#Choose a direction function
#Second decision
def pickDirection():
    time.sleep(3)
    while True:
        print("\nYou... \n1) Go left to Gerudo \n2) Go right to Hebra \n3) Options")
        choiceTwo = input("Enter a number to move forward: ")
        global location #References the global variable "location"
        if choiceTwo == "1": 
            location = gerudo.name
            print("\nGerudo is a desert region full of skilled warriors. \nYour journey through Gerudo is hot and exhausting. \nAfter traveling for a few hours, you come across a merchant selling Hydromelons.")
            merchant(gerudo.food, gerudo.monster) #Goes to the third decision
            break
        elif choiceTwo == "2":
            location = hebra.name
            print("\nHebra is an icy region with dangerous mountain terrain. \nYour journey through Hebra is cold and tiring. \nAfter traveling for a few hours, you come across a merchant selling Spicy Peppers.")
            merchant(hebra.food, hebra.monster) #Goes to the third decision
            break
        elif choiceTwo == "3":
            titleScreen("CONTINUE")

#Buy from the merchant function. Parameters are strings
#Third decision
def merchant(foodItem, monster):
    time.sleep(3)
    while True:
        print(f"\nYou... \n1) Pay 5 rupees for {foodItem} \n2) Who needs {foodItem} when you have apples? \n3) Options")
        choiceThree = input("Enter a number to move forward: ")
        if choiceThree == "1":
            resources["rupees"] -= 5 #Subtracts 5 from "rupees"
            resources["food"].append(foodItem) #adds hydromelon or spicy peppers to "food"
            print(f'\nThe {foodItem} give you a lot of energy. You feel like you can travel for hours now.')
            time.sleep(3)
            print(f"{monster}!")
            #Checks the location variable and goes to the fourth decision
            if location == gerudo.name:
                monsterBattle(gerudo.monster, gerudo.place, gerudo.weapon)
            else:
                monsterBattle(hebra.monster, hebra.place, hebra.weapon)
            break
        elif choiceThree == "2":
            print(f'\nThe apples were still good, plus you saved 5 rupees. It is much better to be rich.')
            time.sleep(3)
            print(f"{monster}!")
            #Checks the location variable and goes to the fourth decision
            if location == gerudo.name:
                monsterBattle(gerudo.monster, gerudo.place, gerudo.weapon)
            else:
                monsterBattle(hebra.monster, hebra.place, hebra.weapon)
            break
        elif choiceThree == "3":
            titleScreen("CONTINUE")

#Fight the monster function. Parameters are strings
#Fourth decision
def monsterBattle(monster, place, weapons):
    time.sleep(3)
    while True:
        print(f"\nYou... \n1) Fight the {monster}! \n2) Run away... \n3) Options")
        choiceFour = input("Enter a number to move forward: ")
        global location
        if choiceFour == "1":
            fightMonster(monster)
            print(f"\nYou made it to {place}. There are {weapons}s for sale.")
            #Checks the location variable and goes to the fifth decision
            if location == gerudo.name:
                getWeapon(gerudo.weapon)
            else:
                getWeapon(hebra.weapon)
            break
        elif choiceFour == "2":
            dodgeMonster(monster)
            print(f"\nYou made it to {place}. There are {weapons}s you can steal.")
            time.sleep(3)
            print("Ummm buy.")
            #Checks the location variable and goes to the fifth decision
            if location == gerudo.name:
                getWeapon(gerudo.weapon)
            else:
                getWeapon(hebra.weapon)
            break
        elif choiceFour == "3":
            titleScreen("CONTINUE")

#Buy the weapon function. Parameter is a string
#Fifth decision
def getWeapon(weapons):
    time.sleep(3)
    while True:
        print(f"\nYou... \n1) Pay 10 rupees for the {weapons} \n2) We already have the Hylian Traveler's Sword... \n3) Options")
        choiceFive = input("Enter a number to move forward: ")
        if choiceFive == "1":
            #Checks if user has enough rupees
            if resources["rupees"] >= 10:
                resources["rupees"] -= 10 #Subtracts 10 from "rupees"
                resources["swords"].append(weapons) #Adds Scimitar or Eagle Bow to "swords"
                print(f"\nYou purchased the {weapons}! You can fight monsters twice as fast now.")
            else:
                print(f"\nYou didn't have enough rupees... \nYou probably should have looked at your resources before you tried to purchase the {weapons}.")
            time.sleep(3)
            print(f"You finally make it out of {location} and into Kakariko village. You should be proud of yourself!")
            time.sleep(3)
            print(f"You spot Cado from a distance. Your big moment comes.")
            giveSword() #Goes to sixth decision
            break
        elif choiceFive == "2":
            print(f"\nYou saved 10 rupees by not getting the {weapons}. You must really love rupees.")
            time.sleep(3)
            print(f"You finally make it out of {location} and into Kakariko village. And you managed to save some money on the way.")
            time.sleep(3)
            print("You see Cado. The moment of truth comes.")
            giveSword() #Goes to sixth decision
            break
        elif choiceFive == "3":
            titleScreen('CONTINUE')

#Give the sword away function
#Sixth decision
def giveSword():
    time.sleep(3)
    while True:
        print("\nYou... \n1) Deliver the Hylian Traveler's Sword \n2) Keep the sword for yourself \n3) Options")
        choiceSix = input("Enter a number to move forward: ")
        if choiceSix == "1":
            print(f"\nUncle will be proud of you! You successfully delivered the sword! Hurray!")
            break
        elif choiceSix == "2":
            print("\nYou are very attached to the Hylian Traveler's Sword, and you couldn't let it go.")
            time.sleep(3)
            print("Uncle will probably be mad at you...")
            time.sleep(3)
            print("What he doesn't know won't hurt him....")
            time.sleep(3)
            print("Probably...")
            break
        elif choiceSix == "3":
            titleScreen("CONTINUE")

##MAIN SCRIPT##

print("======THE LEGEND OF ZELDA: ADVENTURES IN HYRULE======\n")
titleScreen("BEGIN")
print("Your name is Link. \nYou live in Hyrule Castle Village with your Uncle Alfon. \nHe is a blacksmith. You help him deliver weapons.")
time.sleep(3)
print("\n\n\nLink...")
time.sleep(3)
print("Link...")
time.sleep(3) 
print("LINK! WAKE UP! \nYou jump out of bed. \nYour uncle is holding out a sword to you. He needs you to deliver the sword.")

#Starts the adventure
takeSword()

#Ends the game
time.sleep(3)
print("\n\nTHE END")