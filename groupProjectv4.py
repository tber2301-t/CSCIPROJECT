"""
    CSCI-1011 Group Project II: Text Excalibur Adventure
    Instructor: Daniel Runningen
    Names: Sumaya Mohamed, Andre Nguyen, Theodore Bervoski
    
    Sources:
    Terminal Clearing - https://stackoverflow.com/questions/2084508/clear-the-terminal-in-python\ 

    Testing Tips:
    Ctrl + C: Stops the program

    Toolbox:
    os.system("cls" if os.name == "nt" else "clear") | Use this to clear the terminal
    os.system("afplay [soundname].mp3 &") | Plays the sound
    
"""
import random
import os # This is required to delete printed text and play sound effects
import time

def TitleScreen():
    global day
    global reputation
    day = 1
    reputation = 1
    print("==================================================")
    print("          LEGENDS OF THE TEXT EXCALIBUR           ")
    print("==================================================")
    time.sleep(1)
    print("1 - Play")
    print("2 - Placeholder")
    print("3 - Credits")
    print("")
    answered = False
    while answered == False:
        userInput = input("> ")
        if userInput == "1":
            os.system("cls" if os.name == "nt" else "clear")
            answered = True
            introduction()
        elif userInput == "2":
            print("Does nothing lol")
        else:
            print("Invalid Response")

def s_print(): # Placeholder
    print("")

def introduction():
    global reputation
    print("In a world where legends are born, there is a mythical")
    print("blade of absolute power that hides within. The Text Excalibur.")
    print("It is said that whoever wields this sword will receive immense")
    print("power and become the legend of all legends.")
    print("Many had sought this blade, but only a few had come close to ")
    print("finding it.")
    print("Now it is your turn to embark on your epic journey and forge ")
    print("your own legend!")
    print("==================================================")
    print("Press ENTER to begin your journey...")
    input()
    os.system("cls" if os.name == "nt" else "clear")
    print("+----------------+")
    print("|     Day 1      |")
    print("+----------------+")
    print("")
    print("Your journey begins in a small village. The place you have always")
    print("lived. The villagers speak of the Text Excalibur and the adventure")
    print("that awaits for those who seek for it.")
    print("You have always dreamed of becoming a legend, and now you have the")
    print("opportunity to make that dream a reality.")
    print("==================================================")
    print("Press ENTER to continue...")
    input()
    os.system("cls" if os.name == "nt" else "clear")
    # Prologue Scenario 1
    print("You packed your belongings and set out on a journey to find the Text")
    print("Excalibur. As you walk through the forest, you see a group of bandits")
    print("harassing a poor, helpless villager.")
    print("")
    print("What will you do? (Enter a number)")
    print("1 - Confront the bandits and save the villager")
    print("2 - Ignore the situation and continue the journey")
    print("3 - Join the bandits in harassing the villager")
    answered = False
    while answered == False:
        userInput = input("> ")
        if userInput == "1":
            print("You bravely step in and confront the bandits, successfully driving them away and saving the villager.")
            reputation += 10
            print(f"Your reputation has increased! Current reputation: {reputation}")
            answered = True
        elif userInput == "2":
            print("You decide to ignore the situation and continue on your journey, leaving the villager to fend for themselves.")
            print("Your reputation has not changed.")
            answered = True
        elif userInput == "3":
            print("You decide to join in the bandits on harassing the villager... (HOW COULD YOU!?)")
            reputation -= 10
            print(f"Your reputation has decreased. Current reputation: {reputation}")
            answered = True
        else:
            print("Invalid Response")
    print("==================================================")
    print("Press ENTER to continue...")
    input()
    os.system("cls" if os.name == "nt" else "clear")
    # Prologue Secnario 2
    print("You entered a dungeon and managed to survive all the traps as you navigate")
    print("through the vast maze. On the final room, the Text Excalibur radiates brightly")
    print("as sunlight from the roof shines on it. However, there is a helpless ancient knight")
    print("standing in your way and protecting the sword. It tries to fight, but could barely")
    print("stand up.")
    print("")
    print("What will you do? (Enter a number)")
    print("1 - Spare and help the knight")
    print("2 - Kill the knight")
    answered = False
    while answered == False:
        userInput = input("> ")
        if userInput == "1":
            print("You spared the knight and healed them. Thanks to your kindness, the knight stood up and steps aside for you to pull the Text Excalibur.")
            reputation += 10
            print(f"Your reputation has increased! Current reputation: {reputation}")
            answered = True
        elif userInput == "2":
            print("The knight vanishes before you strike, and casted a bad omen on you...")
            reputation -= 30
            print(f"Your reputation has decreased. Current reputation: {reputation}")
            answered = True
        else:
            print("Invalid Response")
    print("==================================================")
    print("Press ENTER to continue...")
    input()
    os.system("cls" if os.name == "nt" else "clear")
    # After Receiving the Excalibur
    print("You approached the Text Excalibur and pulled it out of the stone.")
    print("You had officially become the legend you always dreamed of. Now it is your choice on")
    print("what kind of legend you will become.")
    print("For the next 7 days, you will face weird situations.")
    print("Your choices will decide your reputation in this world.")
    print("Will you be a noble hero or an absolute menace?")
    print("==================================================")
    print("Press ENTER to continue your journey...")
    input()
    os.system("cls" if os.name == "nt" else "clear")
    scenarioPicker()

def scenarioPicker():
    global day
    global reputation
    day += 1
    while day < 7:
        # Day
        print("+----------------+")
        print(f"|     Day {day}      |")
        print("+----------------+")
        numbersOfScenarios = random.randint(3, 5) # Picks how many scenarios the user will encounter on this day
        scenarioEncountered = 0 # Counts how many scenarios the user has encountered
        while scenarioEncountered != numbersOfScenarios:  
            randomScenario = random.randint(1, 22) 
            if randomScenario == 1: 
                print("\nA wizard can't open a jar of pickles. He wants Excalibur.")
                print("Which option will you choose?")
                print("1 - pop the seal safely with the sword handle guard")
                print("2 - smash the jar completely into his lunch")
                print("3 - eat.")
                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("WOW! The wizard gave you gold.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print("Oh no! The glass shards poked the wizard's eye. He cursed you.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    elif user_input == "3":
                        print("")
                        print("You pulled out a piece of bread from your inventory and eat while staring blankly at the wizard. The wizard stares at you in confusion.")
                        print("Your reputation has not changed.")
                        answered = True
                    else:
                        print("Invalid Response")
            elif randomScenario == 2:
                print("A tavern guy says u used Excalibur to cut bread. Smh.")
                print("Which option will you choose?")
                print("1 - threaten to butter everyone's toast with it instead")
                print("2 - use Excalibur to clean your nasty fingernails")
                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("The tavern laughs. Everyone feels comfortable around you now.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print(" Disgusting! Everyone is scared of you now.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response")
            elif randomScenario == 3:
                print("\nA goblin thinks Excalibur is a toothpick and wants to rent it.")
                print("Which option will you choose?")
                print("1 - say no but give him a normal tree twig")
                print("2 - charge him 50 gold coins and no refunds")
                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("He liked the twig.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print("Scammed a goblin. Not very admirable.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response") # Scenario Goes Here
            elif randomScenario == 4:
                print("A super mad goose blocks a bridge. Excalibur wants to fight it lol.")
                print("Which option will you choose?")
                print("1 - bow to the goose and walk the long way around")
                print("2 - fight the goose in an epic sword duel")
                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("You respected the goose. Unexpected.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print("The goose stole your sword holder. L.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response") # Scenario Goes Here
                        print("placeholder") # Delete this line of code
            elif randomScenario == 5:
                print("\n Someone glued Excalibur to a massive rock while you slept.")
                print("Which option will you choose?")
                print("1 - Stay calm and look for some glue remover")
                print("2 - Hunt down the culprit and slay them.")
                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("Very mature of you. Rep up!")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print("oh, so you don't know how to take a joke either huh.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response")
            elif randomScenario == 6:
                print("\nA bard recites a poem but rhymes Excalibur with calendar.")
                print("Which option will you choose?")
                print("1 - sigh loudly, take the bad poem, and tip him anyway")
                print("2 - Snatch his instrument and stomp on it.")
                print("3 - UNLEASH THE FULL POWER OF EXCALIBUR")
                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("You supported his performance anyway. Good.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print("RIP his lute.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    elif user_input == "3":
                        print("")
                        print("You unleashed the full power of excalibur to wipe out his pitiful existence. Everyone around you panics and runs away.")
                        reputation -= 50
                        print(f"Your reputation has significantly decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response")
            elif randomScenario == 7:
                print("\nA powerful mage is spreading rumors about you around town because he wants Excalibur for himself.")
                print("Which option will you choose?")
                print("1 - Invite him to the tavern and have a drink with him.")
                print("2 - Confront him about it and challenge him to a duel in the town square.")

                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("Good job! The rumors have died down.")
                        reputation +=10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True 
                    elif user_input == "2":
                        print("")
                        print("You killed him! Everyone avoids you now.")
                        reputation -=10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response")
            elif randomScenario == 8:
                print("\nA witch wants to channel her energy through Excalibur to cast spells.")
                print("Which option will you choose?")
                print("1 - Threaten to behead her on the spot for the audacity.")
                print("2 - Allow her to do it.")

                answered = False 
                while answered == False:
                    user_input = input("> ") 
                    if user_input == "1":
                        print("")
                        print("The witch backs off.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True 
                    elif user_input == "2":
                        print("")
                        print("The towns people don't trust you no more.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True 
                    else:
                        print("Invalid Response")
            elif randomScenario == 9:
                print("\nA soul shifter has run wild and is on a rampage stealing people's energy.")
                print("Which option do you choose?")
                print("1 - Use Excalibur to off him.")
                print("2 - Let him go because he was your closest friend.")

                answered = False 
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("Yay! The towns people trust you again.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True 
                    elif user_input == "2":
                        print("")
                        print("You're not really liked in town at the moment.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True 
                    else:
                        print ("Invalid Response")
            elif randomScenario == 10:
                print("\nThe Unanimous Assembly is pressuring you to hand over the Excalibur.")
                print("Which option will you choose?")
                print("1 - Challenge them for it.")
                print("2 - Hand it over.")

                answered = False 
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("You won! You get to keep Excalibur")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print("You lost Excalibur. Whomp...")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response")
            elif randomScenario == 11:
                print("\nAn older, powerful mage has swapped bodies with his heir against his will and later killed him to avoid suspicion.")
                print("Which option will you choose?")
                print("1 - Use Excalibur's magic to reveal the sorcery before they burn the body and kill the shifter.")
                print("2 - Feel sympathy for the old man and let it go.")

                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("Good choice, you saved many from getting killed by him.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print("The soul shifter ran wild and killed many. Everyone knows you let him go. You are now blacklisted.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response")
            elif randomScenario == 12:
                print("\nYou find a block of cheese to dense to cut with a normal knife.")
                print("Which option will you choose?")
                print("1 - Slice it with excalibur and share it evenly with hungry townspeople.")
                print("2 - Catapult the heavy cheese block into your neighbor's open window.")

                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("The townspeople were very grateful and threw you a feast.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print("The cheese shattered the window and hit your neighbor making him very angry.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response")
            elif randomScenario == 13:
                print("\nA beast blocks the road and demands a funny joke instead of a riddle.")
                print("Which option will you choose?")
                print("1 - Use excalibur as a fake microphone to tell the joke.")
                print("2 - Poke its ribs with the scabbard until it leaves.")

                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("The beast roars with laughter and lets you pass.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print("The beast bites your arm before leaving.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response")
            elif randomScenario == 14:
                print("\nA villagers antique toaster is possessed by a bread burning demon.")
                print("Which option will you choose?")
                print("1 - Use excalibur to safely trap the fire demon.")
                print("2 - Demand 50 gold coins from the owner before smashing the toaster.")

                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("The fire demon is trapped and the antique is working again. The owner thanked you and gave you a pouch of gold coins in return.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print("The toaster explodes and causes the whole house to catch on fire.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response")
            elif randomScenario == 15:
                print("\nThe arrogant crown prince falls asleep exposed on a public park bench.")
                print("Which option will you choose?")
                print("1 - Stand guard nearby and shade him using your outer cloak.")
                print("2 - Shave off half his royal mustache with excalibur's sharp edge.")
                print("3 - Ignore him.")

                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("The prince wakes up refreshed and gives you a token.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print("The prince wakes up screaming and orders your execution.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    elif user_input == "3":
                        print("")
                        print("You minded your own business and walked away.")
                        print("Your reputation has not changed.")
                    else:
                        print("Invalid Response")
            elif randomScenario == 16:
                print("\nA sketchy merchant is selling plastic toys labelled 'Genuine Excalibur 2'.")
                print("Which option will you choose?")
                print("1- Reveal your real blade to warn the gullible tourists.")
                print("2- Demand a 50% cut out of his scam profits to stay quiet.")

                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("The tourists are admired by your honesty and offer to buy you lunch.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print("The seller runs off with your share.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response")
            elif randomScenario == 17:
                print("\nA child is sinking in quicksand that only releases people who tell secrets.")
                print("Which option will you choose?")
                print("1- Extend your long sword hand to pull the child out.")
                print("2- Write down the kid's secrets for blackmail material.")

                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("The child is safe.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("The child sinks completely. Not good.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response")
            elif randomScenario == 18:
                print("\nYou find a magical puddle where gravity is revered, pulling things upward.")
                print("Which option will you choose?")
                print("1- Plant Excalibur deeply to plant as a safety handrail.")
                print("2- Push a merchant's cart in and watch it float into space.")

                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("Travelers pass by safely by holding onto your hilt.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("The poor merchant loses his entire life savings bcz of u.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response")
            elif randomScenario == 19:
                print("\nYou're walking down the road and it suddenly starts raining pink glitter instead of snow.")
                print("Which option will you choose?")
                print("1- Spin your sword like a helicopter to clear a path.")
                print("2- Throw blinding pink glitter into the guards' eyes.")

                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("Great job! You helped a caravan of lost travelers to navigate through the storm.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print("The blinded guards mistake each other for enemies and kill each other.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response")
            elif randomScenario == 20:
                print("\nA massive wall of thorny vines blocks the highway, screaming when cut.")
                print("Which option will you choose?")
                print("1- Tap a soft melody on the your steal to soothe it asleep.")
                print("2- Pour hot sauce directly on the roots to burn it out of the way.")

                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("The vines calmly part opening up the path again.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print("The vines scream louder, setting off a toxic smoke cloud.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response")
            elif randomScenario == 21:
                print("\nAn opposing kingdom plans to raid your hometown. They do this to expand their land and wipe the town off the face of Earth.")
                print("Which option will you choose?")
                print("1 - Arrange a peace treaty.")
                print("2 - UNLEASH THE FULL POWER OF THE EXCALIBUR.")
                print("3 - Challenge them to Steel Ball Run.")
                user_input = input("> ")
                if user_input == "1":
                    print("")
                    print("You arrive to the opposing kingdom, and negotiate with them. It went out")
                    reputation += 50
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    answered = True
                elif user_input == "2":
                    print("")
                    print("You arrive to the opposing kingdom, and channeled the full power of Excalibur, mercilessly destroying every structures and people in powerful blows.")
                    reputation -= 50
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    answered = True
                elif user_input == "3":
                    print("")
                    print("You arrive to the opposing kingdom, and challenged them on what you call a Steel Ball Run. They are confused on what you are trying to say.")
                    print("Your reputation did not change")
                else:
                    print("Invalid Response")
            else:
                print("\nA terrible street magician locked himself inside a chest by accident.")
                print("Which option will you choose?")
                print("1- Pry open the chest hinges to save him from suffocating.")
                print("2- Push the chest into a bush so he can practice escaping.")

                answered = False
                while answered == False:
                    user_input = input("> ")
                    if user_input == "1":
                        print("")
                        print("The magician gasps for air and gives you a magic card.")
                        reputation += 10
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        answered = True
                    elif user_input == "2":
                        print("")
                        print("The box falls into thorns, and the crowd boos you.")
                        reputation -= 10
                        print(f"Your reputation has decreased. Current reputation: {reputation}")
                        answered = True
                    else:
                        print("Invalid Response")
            print("==================================================")
            print("Press ENTER to continue...")
            input()
            os.system("cls" if os.name == "nt" else "clear")
            scenarioEncountered += 1 # This variable remains at the end of this while loop
        day += 1
    ending()

def ending():
    global reputation
    print("+----------------+")
    print("|     Day 7      |")
    print("+----------------+")
    print("")
    print("In a world where legends have settled, your seven day")
    print("journey across the realm has finally come to an end.")
    print("The mystical power of the Text Excalibur has recognized")
    print("your deeds, casting a permanent reflection upon your soul.")
    print("The choices you have made along the way have forged an")
    print("everlasting fate for this kingdom.")
    print("History books will forever record the weight of your choices,")
    print("and generations to come will remember the name of the")
    print("one who held the mythical blade.")
    print("")
    print(f"Your reputation stands at: {reputation}")

    if reputation > 200:
        print("You are remembered as a noble hero, a savior of absolute light")
    elif reputation >= 100 and reputation < 200:
        print("You are remembered as a good adventurer who protected the weak.")
    elif reputation >= -100 and reputation < 100:
        print("You are remembered as a neutral wanderer who walked their own path.")
    elif reputation < -100 and reputation > -200:
        print("You are remembered as a rogue menace who caused trouble across the land.")
    else:
        print("You are remembered as an absolute villain, a dark force to be feared.")
    print("")
    print("Your legacy is cemented, and your epic tale is complete.")
    print("========================================================")
    print("Press ENTER to continue...")
    input()
    os.system("cls" if os.name == "nt" else "clear")
    TitleScreen()

def battle(): # WIP
    global knightBattle
    global bob
    if knightBattle == True:
        print("")
    elif bob == False:
        print("")
    else:
        print("error")

def bossMusic():
    global knightBattle
    global bob

day: int = 1
reputation: int = 1
knightBattle: bool = False
bob: bool = False

TitleScreen()
