"""
    CSCI-1011 Group Project II: Text Excalibur Adventure
    Instructor: Daniel Runningen
    Names: Sumaya Mohamed, Andre Nguyen, Theodore Bervoski
    
    Sources:
    Terminal Clearing - https://stackoverflow.com/questions/2084508/clear-the-terminal-in-python\ 
    import Time - https://docs.python.org/3/library/time.html
    playsound3 - https://pypi.org/project/playsound3/
    pathlib - https://docs.python.org/3/library/pathlib.html 

    Testing Tips:
    Ctrl + C: Stops the program

    Toolbox:
    os.system("cls" if os.name == "nt" else "clear") | Use this to clear the terminal
    playsound(f"{pathDir}/[sound]", block=[bool]) | [sound] is the name of the sound file and [bool] is whether the program should be paused to play the sound or play in background as it continues running (Usually we put this to False).
    sPrint(String, float speed) | The lower the increment, the faster the line prints
    sleep(seconds) | The reason why I want you to use this instead of time.sleep() is so that if the user prefers not to wait, then they can skip it

    IMPORTANT NOTES:
    Before running this program, make sure you have already typed in "pip install playsound3", unless you don't want sound for better experience.

"""
import random
import os # This is required to delete printed text
import time
from pathlib import Path
from playsound3 import playsound

pathDir = Path(__file__).resolve().parent # This creates an automatic pathway that allows the program to play a sound

# ============================================================
# DICTIONARY
# ============================================================

# This is our dictionary. Instead of having a huge if and elif
# statement for every scenario, I put all the scenario information inside
# one dictionary. Each number, like 1, 2, 3, and so on, represents a
# scenario.

 
scenarios = {
    1: {
        "scenario": "\nA wizard can't open a jar of pickles. He wants Excalibur.",
        "choices": [
            "1 - pop the seal safely with the sword handle guard",
            "2 - smash the jar completely into his lunch",
            "3 - eat."
        ],
        "outcomes": {
            "1": ("WOW! The wizard gave you gold.", 10),
            "2": ("Oh no! The glass shards poked the wizard's eye. He cursed you.", -10),
            "3": ("You pulled out a piece of bread from your inventory and eat while staring blankly at the wizard. The wizard stares at you in confusion.", 0)
        }
    },

    2: {
        "scenario": "A tavern guy says u used Excalibur to cut bread. Smh.",
        "choices": [
            "1 - threaten to butter everyone's toast with it instead",
            "2 - use Excalibur to clean your nasty fingernails"
        ],
        "outcomes": {
            "1": ("The tavern laughs. Everyone feels comfortable around you now.", 10),
            "2": (" Disgusting! Everyone is scared of you now.", -10)
        }
    },

    3: {
        "scenario": "\nA goblin thinks Excalibur is a toothpick and wants to rent it.",
        "choices": [
            "1 - say no but give him a normal tree twig",
            "2 - charge him 50 gold coins and no refunds"
        ],
        "outcomes": {
            "1": ("He liked the twig.", 10),
            "2": ("Scammed a goblin. Not very admirable.", -10)
        }
    },

    4: {
        "scenario": "A super mad goose blocks a bridge. Excalibur wants to fight it lol.",
        "choices": [
            "1 - bow to the goose and walk the long way around",
            "2 - fight the goose in an epic sword duel"
        ],
        "outcomes": {
            "1": ("You respected the goose. Unexpected.", 10),
            "2": ("The goose stole your sword holder. L.", -10)
        }
    },

    5: {
        "scenario": "\n Someone glued Excalibur to a massive rock while you slept.",
        "choices": [
            "1 - Stay calm and look for some glue remover",
            "2 - Hunt down the culprit and slay them."
        ],
        "outcomes": {
            "1": ("Very mature of you. Rep up!", 10),
            "2": ("oh, so you don't know how to take a joke either huh.", -10)
        }
    },

    6: {
        "scenario": "\nA bard recites a poem but rhymes Excalibur with calendar.",
        "choices": [
            "1 - sigh loudly, take the bad poem, and tip him anyway",
            "2 - Snatch his instrument and stomp on it.",
            "3 - UNLEASH THE FULL POWER OF EXCALIBUR"
        ],
        "outcomes": {
            "1": ("You supported his performance anyway. Good.", 10),
            "2": ("RIP his lute.", -10),
            "3": ("You unleashed the full power of excalibur to wipe out his pitiful existence. Everyone around you panics and runs away.", -50)
        }
    },

    7: {
        "scenario": "\nA powerful mage is spreading rumors about you around town because he wants Excalibur for himself.",
        "choices": [
            "1 - Invite him to the tavern and have a drink with him.",
            "2 - Confront him about it and challenge him to a duel in the town square."
        ],
        "outcomes": {
            "1": ("Good job! The rumors have died down.", 10),
            "2": ("You killed him! Everyone avoids you now.", -10)
        }
    },

    8: {
        "scenario": "\nA witch wants to channel her energy through Excalibur to cast spells.",
        "choices": [
            "1 - Threaten to behead her on the spot for the audacity.",
            "2 - Allow her to do it."
        ],
        "outcomes": {
            "1": ("The witch backs off.", 10),
            "2": ("The towns people don't trust you no more.", -10)
        }
    },

    9: {
        "scenario": "\nA soul shifter has run wild and is on a rampage stealing people's energy.",
        "choices": [
            "1 - Use Excalibur to off him.",
            "2 - Let him go because he was your closest friend."
        ],
        "outcomes": {
            "1": ("Yay! The towns people trust you again.", 10),
            "2": ("You're not really liked in town at the moment.", -10)
        }
    },

    10: {
        "scenario": "\nThe Unanimous Assembly is pressuring you to hand over the Excalibur.",
        "choices": [
            "1 - Challenge them for it.",
            "2 - Hand it over."
        ],
        "outcomes": {
            "1": ("You won! You get to keep Excalibur", 10),
            "2": ("You lost Excalibur. Whomp...", -10)
        }
    },

    11: {
        "scenario": "\nAn older, powerful mage has swapped bodies with his heir against his will and later killed him to avoid suspicion.",
        "choices": [
            "1 - Use Excalibur's magic to reveal the sorcery before they burn the body and kill the shifter.",
            "2 - Feel sympathy for the old man and let it go."
        ],
        "outcomes": {
            "1": ("Good choice, you saved many from getting killed by him.", 10),
            "2": ("The soul shifter ran wild and killed many. Everyone knows you let him go. You are now blacklisted.", -10)
        }
    },

    12: {
        "scenario": "\nYou find a block of cheese to dense to cut with a normal knife.",
        "choices": [
            "1 - Slice it with excalibur and share it evenly with hungry townspeople.",
            "2 - Catapult the heavy cheese block into your neighbor's open window."
        ],
        "outcomes": {
            "1": ("The townspeople were very grateful and threw you a feast.", 10),
            "2": ("The cheese shattered the window and hit your neighbor making him very angry.", -10)
        }
    },

    13: {
        "scenario": "\nA beast blocks the road and demands a funny joke instead of a riddle.",
        "choices": [
            "1 - Use excalibur as a fake microphone to tell the joke.",
            "2 - Poke its ribs with the scabbard until it leaves."
        ],
        "outcomes": {
            "1": ("The beast roars with laughter and lets you pass.", 10),
            "2": ("The beast bites your arm before leaving.", -10)
        }
    },

    14: {
        "scenario": "\nA villagers antique toaster is possessed by a bread burning demon.",
        "choices": [
            "1 - Use excalibur to safely trap the fire demon.",
            "2 - Demand 50 gold coins from the owner before smashing the toaster."
        ],
        "outcomes": {
            "1": ("The fire demon is trapped and the antique is working again. The owner thanked you and gave you a pouch of gold coins in return.", 10),
            "2": ("The toaster explodes and causes the whole house to catch on fire.", -10)
        }
    },

    15: {
        "scenario": "\nThe arrogant crown prince falls asleep exposed on a public park bench.",
        "choices": [
            "1 - Stand guard nearby and shade him using your outer cloak.",
            "2 - Shave off half his royal mustache with excalibur's sharp edge.",
            "3 - Ignore him."
        ],
        "outcomes": {
            "1": ("The prince wakes up refreshed and gives you a token.", 10),
            "2": ("The prince wakes up screaming and orders your execution.", -10),
            "3": ("You minded your own business and walked away.", 0)
        }
    },

    16: {
        "scenario": "\nA sketchy merchant is selling plastic toys labelled 'Genuine Excalibur 2'.",
        "choices": [
            "1- Reveal your real blade to warn the gullible tourists.",
            "2- Demand a 50% cut out of his scam profits to stay quiet."
        ],
        "outcomes": {
            "1": ("The tourists are admired by your honesty and offer to buy you lunch.", 10),
            "2": ("The seller runs off with your share.", -10)
        }
    },

    17: {
        "scenario": "\nA child is sinking in quicksand that only releases people who tell secrets.",
        "choices": [
            "1- Extend your long sword hand to pull the child out.",
            "2- Write down the kid's secrets for blackmail material."
        ],
        "outcomes": {
            "1": ("The child is safe.", 10),
            "2": ("The child sinks completely. Not good.", -10)
        }
    },

    18: {
        "scenario": "\nYou find a magical puddle where gravity is revered, pulling things upward.",
        "choices": [
            "1- Plant Excalibur deeply to plant as a safety handrail.",
            "2- Push a merchant's cart in and watch it float into space."
        ],
        "outcomes": {
            "1": ("Travelers pass by safely by holding onto your hilt.", 10),
            "2": ("The poor merchant loses his entire life savings bcz of u.", -10)
        }
    },

    19: {
        "scenario": "\nYou're walking down the road and it suddenly starts raining pink glitter instead of snow.",
        "choices": [
            "1- Spin your sword like a helicopter to clear a path.",
            "2- Throw blinding pink glitter into the guards' eyes."
        ],
        "outcomes": {
            "1": ("Great job! You helped a caravan of lost travelers to navigate through the storm.", 10),
            "2": ("The blinded guards mistake each other for enemies and kill each other.", -10)
        }
    },

    20: {
        "scenario": "\nA massive wall of thorny vines blocks the highway, screaming when cut.",
        "choices": [
            "1- Tap a soft melody on the your steal to soothe it asleep.",
            "2- Pour hot sauce directly on the roots to burn it out of the way."
        ],
        "outcomes": {
            "1": ("The vines calmly part opening up the path again.", 10),
            "2": ("The vines scream louder, setting off a toxic smoke cloud.", -10)
        }
    },

    21: {
        "scenario": "\nAn opposing kingdom plans to raid your hometown. They do this to expand their land and wipe the town off the face of Earth.",
        "choices": [
            "1 - Arrange a peace treaty.",
            "2 - UNLEASH THE FULL POWER OF THE EXCALIBUR.",
            "3 - Challenge them to Steel Ball Run."
        ],
        "outcomes": {
            "1": ("You arrive to the opposing kingdom, and negotiate with them. It went out", 50),
            "2": ("You arrive to the opposing kingdom, and channeled the full power of Excalibur, mercilessly destroying every structures and people in powerful blows.", -50),
            "3": ("You arrive to the opposing kingdom, and challenged them on what you call a Steel Ball Run. They are confused on what you are trying to say.", 0)
        }
    },

    22: {
        "scenario": "\nA terrible street magician locked himself inside a chest by accident.",
        "choices": [
            "1- Pry open the chest hinges to save him from suffocating.",
            "2- Push the chest into a bush so he can practice escaping."
        ],
        "outcomes": {
            "1": ("The magician gasps for air and gives you a magic card.", 10),
            "2": ("The box falls into thorns, and the crowd boos you.", -10)
        }
    }
}


# ============================================================
# FUNCTIONS
# ============================================================

# basically the reputation system upgraded
 
def run_scenario(random_scenario: int):  # this function is basically responsible for running a scenario. It takes the random scenario number,
    global reputation                    # finds that scenario in our dictionary, prints the description and choices, gets the player's answer, and changes the reputation.”

    scenario = scenarios[random_scenario] #This line takes the random number and uses it to find the matching scenario in the dictionary.

    print(scenario["scenario"])
    print("Which option will you choose?")
    
    for choice in scenario["choices"]:
        print(choice)

    answered = False

    while answered == False:
        user_input = input("> ")

        if user_input in scenario["outcomes"]:
            outcome, reputation_change = scenario["outcomes"][user_input]

            print("")

            if random_scenario == 1 and user_input == "3":
                print(outcome)
                print("Your reputation has not changed.")

            elif random_scenario == 2 and user_input == "2":
                print(outcome)
                reputation += reputation_change
                print(f"Your reputation has decreased. Current reputation: {reputation}")
                try:
                    playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                except:
                    pass

            elif random_scenario == 3:
                print(outcome)

                if user_input == "1":
                    reputation += reputation_change
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    reputation += reputation_change
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass

            elif random_scenario == 4:
                print(outcome)

                if user_input == "1":
                    reputation += reputation_change
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    reputation += reputation_change
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass

            elif random_scenario == 6 and user_input == "3":
                print(outcome)
                reputation += reputation_change
                print(f"Your reputation has significantly decreased. Current reputation: {reputation}")
                playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)

            elif random_scenario == 7:
                print(outcome)
                reputation += reputation_change

                if user_input == "1":
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)

            elif random_scenario == 8:
                print(outcome)
                reputation += reputation_change

                if user_input == "1":
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass
            elif random_scenario == 9:
                print(outcome)
                reputation += reputation_change

                if user_input == "1":
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass

            elif random_scenario == 10:
                print(outcome)
                reputation += reputation_change

                if user_input == "1":
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass

            elif random_scenario == 11:
                print(outcome)
                reputation += reputation_change

                if user_input == "1":
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass

            elif random_scenario == 12:
                print(outcome)
                reputation += reputation_change

                if user_input == "1":
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass

            elif random_scenario == 13:
                print(outcome)
                reputation += reputation_change

                if user_input == "1":
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass

            elif random_scenario == 14:
                print(outcome)
                reputation += reputation_change

                if user_input == "1":
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass

            elif random_scenario == 15 and user_input == "3":
                print(outcome)
                print("Your reputation has not changed.")
                answered = True

            elif random_scenario == 16:
                print(outcome)
                reputation += reputation_change

                if user_input == "1":
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass

            elif random_scenario == 17:
                print(outcome)
                reputation += reputation_change

                if user_input == "1":
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass

            elif random_scenario == 18:
                print(outcome)
                reputation += reputation_change

                if user_input == "1":
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass

            elif random_scenario == 19:
                print(outcome)
                reputation += reputation_change

                if user_input == "1":
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass

            elif random_scenario == 20:
                print(outcome)
                reputation += reputation_change

                if user_input == "1":
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass

            elif random_scenario == 21:
                print(outcome)
                reputation += reputation_change

                if user_input == "1":
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                elif user_input == "2":
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass
                else:
                    print("Your reputation did not change")

            elif random_scenario == 22:
                print(outcome)
                reputation += reputation_change

                if user_input == "1":
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                else:
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass

            else:
                print(outcome)
                reputation += reputation_change

                if reputation_change > 0:
                    print(f"Your reputation has increased! Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationIncreased", block=False)
                    except:
                        pass
                elif reputation_change < 0:
                    print(f"Your reputation has decreased. Current reputation: {reputation}")
                    try:
                        playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                    except:
                        pass
                else:
                    print("Your reputation has not changed.")

            answered = True

        else:
            print("Invalid Response")


def run_day(day_number):  # day system function: Each day randomly chooses between 3 and 5 scenarios, just like our original game did.
    print("+----------------+")
    print(f"|     Day {day_number}      |")
    print("+----------------+")

    numbersOfScenarios = random.randint(3, 5) #This randomly decides whether the player gets 3, 4, or 5 scenarios that day.
    scenarioEncountered = 0

    while scenarioEncountered != numbersOfScenarios:
        randomScenario = random.randint(1, 22) # Then it randomly chooses one of our 22 scenarios.

        run_scenario(randomScenario)

        print("==================================================")
        print("Press ENTER to continue...")
        input()
        os.system("cls" if os.name == "nt" else "clear")

        scenarioEncountered += 1

def sleep(duration):
    global skipTime
    if skipTime == False:
        time.sleep(duration)

def slowPrint(text, delay=0.02):
    global skipTime
    if skipTime == True:
        print(text)
        return
    
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

# The two functions work together. run_day() controls how many
# scenarios happen during the day, and run_scenario() controls what
# happens inside each individual scenario.

# ============================================================
# MAIN GAME
# ============================================================

def TitleScreen():
    global day
    global reputation
    day = 1
    reputation = 1
    print("==================================================")
    print("          LEGENDS OF THE TEXT EXCALIBUR           ")
    print("==================================================")
    sleep(2)
    print("1 - Play")
    sleep(1)
    print("2 - Credits")
    print("")
    answered = False
    while answered == False:
        userInput = input("> ")
        if userInput == "1":
            os.system("cls" if os.name == "nt" else "clear")
            answered = True
            introduction()
        elif userInput == "2":
            os.system("cls" if os.name == "nt" else "clear")
            answered = True
            credits()
        else:
            print("Invalid Response")

def credits():
    print("Credits")
    print("")
    print("Director: Andre Nguyen")
    print("Developers: Sumaya Mohamed, Theodore Bervoski")
    print("")
    print("1 - Back")
    answered = False
    while answered == False:
        userInput = input("> ")
        if userInput == "1":
            answered = True
            os.system("cls" if os.name == "nt" else "clear")
            TitleScreen()
        else:
            print("Invalid Response")

def introduction():
    global reputation
    slowPrint("In a world where legends are born, there is a mythical")
    slowPrint("blade of absolute power that hides within. The Text Excalibur.")
    slowPrint("It is said that whoever wields this sword will receive immense")
    slowPrint("power and become the legend of all legends.")
    slowPrint("Many had sought this blade, but only a few had come close to ")
    slowPrint("finding it.")
    slowPrint("Now it is your turn to embark on your epic journey and forge ")
    slowPrint("your own legend!")
    sleep(2)
    print("==================================================")
    print("Press ENTER to begin your journey...")
    input()
    os.system("cls" if os.name == "nt" else "clear")
    print("+----------------+")
    print("|     Day 1      |")
    print("+----------------+")
    print("")
    slowPrint("Your journey begins in a small village. The place you have always")
    slowPrint("lived. The villagers speak of the Text Excalibur and the adventure")
    slowPrint("that awaits for those who seek for it.")
    slowPrint("You have always dreamed of becoming a legend, and now you have the")
    slowPrint("opportunity to make that dream a reality.")
    sleep(2)
    print("==================================================")
    print("Press ENTER to continue...")
    input()
    os.system("cls" if os.name == "nt" else "clear")
    # Prologue Scenario 1
    slowPrint("You packed your belongings and set out on a journey to find the Text")
    slowPrint("Excalibur. As you walk through the forest, you see a group of bandits")
    slowPrint("harassing a poor, helpless villager.")
    sleep(2)
    print("")
    print("What will you do? (Enter a number)")
    print("1 - Confront the bandits and save the villager")
    print("2 - Ignore the situation and continue the journey")
    print("3 - Join the bandits in harassing the villager")
    answered = False
    while answered == False:
        userInput = input("> ")
        if userInput == "1":
            slowPrint("You bravely step in and confront the bandits, successfully driving them away and saving the villager.")
            reputation += 10
            sleep(2)
            print(f"Your reputation has increased! Current reputation: {reputation}")
            try:
                playsound(f"{pathDir}/ReputationIncreased.mp3", block=False)
            except:
                pass
            answered = True
        elif userInput == "2":
            slowPrint("You decide to ignore the situation and continue on your journey, leaving the villager to fend for themselves.")
            sleep(2)
            print("Your reputation has not changed.")
            answered = True
        elif userInput == "3":
            slowPrint("You decide to join in the bandits on harassing the villager... (HOW COULD YOU!?)")
            reputation -= 10
            sleep(2)
            print(f"Your reputation has decreased. Current reputation: {reputation}")
            try:
                playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
            except:
                pass
            answered = True
        else:
            print("Invalid Response")
    sleep(1)
    print("==================================================")
    print("Press ENTER to continue...")
    input()
    os.system("cls" if os.name == "nt" else "clear")
    # Prologue Secnario 2
    slowPrint("You entered a dungeon and managed to survive all the traps as you navigate")
    slowPrint("through the vast maze. On the final room, the Text Excalibur radiates brightly")
    slowPrint("as sunlight from the roof shines on it. However, there is a helpless ancient knight")
    slowPrint("standing in your way and protecting the sword. It tries to fight, but could barely")
    slowPrint("stand up.")
    sleep(2)
    print("")
    print("What will you do? (Enter a number)")
    print("1 - Spare and help the knight")
    print("2 - Kill the knight")
    answered = False
    while answered == False:
        userInput = input("> ")
        if userInput == "1":
            slowPrint("You spared the knight and healed them. Thanks to your kindness, the knight stood up and steps aside for you to pull the Text Excalibur.")
            reputation += 10
            sleep(2)
            print(f"Your reputation has increased! Current reputation: {reputation}")
            try:
                playsound(f"{pathDir}/ReputationIncreased.mp3", block=False)
            except:
                pass
            answered = True
        elif userInput == "2":
            global knightBattle
            print("The knight swiftly parries your attack and shoves you back. Turns out, the knight was just pretending to be old and weak. Extremely powerful aura eminates from the knight. It lets out an ear-shattering cry, destabilizing the dungeon and bringing it to the verge of collapsing. Now it shall attack you!")
            reputation -= 30
            sleep(2)
            print(f"Your reputation has decreased. Current reputation: {reputation}")
            try:
                playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
            except:
                pass
            answered = True
            knightBattle = True
            sleep(2)
            
        else:
            print("Invalid Response")
    sleep(1)
    print("==================================================")
    print("Press ENTER to continue...")
    input()
    if knightBattle == True:
        battle()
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
        run_day(day)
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
    os.system("cls" if os.name == "nt" else "clear")
    global knightBattle
    global bob
    global reputation
    if knightBattle == True:
        playerHP = 100
        knightHP = 1000
        slowPrint("-- THE ANCIENT KNIGHT --", 0.05)
        slowPrint(f"HP: {knightHP}")
        print("")
        slowPrint("The knight stands before you, its armor gleaming with an otherworldly light. It is clear that this is no ordinary knight, but a powerful being that has been guarding the Text Excalibur for centuries.")
        sleep(2)
        knightDefeated = False
        while knightDefeated == False:
            print("")
            print(f"Your current HP: {playerHP}")
            print("")
            print("What will you do?")
            print("1 - Attack")
            print("2 - Attempt to reason with the knight")
            print("3 - Heal")
            answered = False
            while answered == False:
                userInput = input("> ")
                print("")
                if userInput == "1":
                    knightRNG = random.randint(1, 4)
                    if knightRNG == 1:
                        playerDamage = random.randint(100, 200)
                        slowPrint(f"You struck the knight with a dagger, dealing {playerDamage} damage and staggering the knight.")
                        knightHP -= playerDamage
                    elif knightRNG == 2:
                        playerDamage = random.randint(100, 200)
                        knightDamage = random.randint(10, 25)
                        slowPrint(f"You struck the knight with a dagger, dealing {playerDamage} damage.")
                        knightHP -= playerDamage
                        if knightHP > 0:
                            slowPrint(f"The knight quickly recovers and retaliates with a powerful strike, dealing {knightDamage} damage to you.")
                            playerHP -= knightDamage
                    elif knightRNG == 3:
                        knightDamage = random.randint(10, 25)
                        slowPrint("You struck the knight with a dagger, but failed to deal any significant damage.")
                        if knightHP > 0:
                            slowPrint(f"The knight scoffs and retaliates with a powerful strike, dealing {knightDamage} damage to you.")
                            playerHP -= knightDamage
                    else:
                        slowPrint("Wow... you both missed LOL")
                    if playerHP < 0:
                        playerHP = 0
                    if knightHP < 0:
                        knightHP = 0
                    print()
                    print(f"Knight's current HP: {knightHP}")
                    print(f"Your current HP: {playerHP}")
                    time.sleep(3)
                    os.system("cls" if os.name == "nt" else "clear")
                    print("-- THE ANCIENT KNIGHT --")
                    print(f"HP: {knightHP}")
                    print("")
                    bossMessage()
                    answered = True
                elif userInput == "2":
                    knightRNG = random.randint(1, 2)
                    if knightRNG == 1:
                        slowPrint("You attempt to reason with the knight, but it is too consumed by its rage and refuses to listen. It attacks you with a powerful strike, leaving you severely injured.")
                        sleep(2)
                        knightDamage = random.randint(10, 25)
                        playerHP -= knightDamage
                        print(f"Your current HP: {playerHP}")
                    else:
                        slowPrint("You attempt to reason with the knight, trying to understand its motivations and find a peaceful resolution. Surprisingly, the knight listens to your words and eventually agrees to let you pass without a fight.")
                        sleep(2)
                        reputation += 20
                        print(f"Your reputation has increased! Current reputation: {reputation}")
                        try:
                            playsound(f"{pathDir}/ReputationIncreased.mp3", block=False)
                        except:
                            pass
                        knightDefeated = True
                        knightBattle = False
                    time.sleep(3)
                    answered = True
                elif userInput == "3":
                    if playerHP >= 100:
                        print("Your health is already full.")
                    else:
                        healAmount = random.randint(10, 25)
                        playerHP += healAmount
                        if playerHP > 100:
                            playerHP = 100
                        slowPrint(f"You take a moment to catch your breath and heal yourself, restoring {healAmount} health.")
                        sleep(1)
                        knightRNG = random.randint(1, 4)
                        if knightRNG == 1:
                            knightDamage = random.randint(5, 12)
                            slowPrint(f"While you are healing, the knight takes the opportunity to strike you with a powerful attack, dealing {knightDamage} damage to you.")
                            sleep(1)
                        elif knightRNG == 2:
                            knightHP += random.randint(5, 20)
                            slowPrint("While you are healing, the knight takes the opportunity to heal itself, restoring some of its health.")
                            sleep(1)
                        print("")
                        print(f"Your current HP: {playerHP}")
                    time.sleep(3)
                    os.system("cls" if os.name == "nt" else "clear")
                    print("-- THE ANCIENT KNIGHT --")
                    print(f"HP: {knightHP}")
                    print("")
                    bossMessage()
                    answered = True
                else:
                    print("Invalid Response") 
            if playerHP <= 0:
                knightBattle = False
                death()
            if knightHP <= 0:
                slowPrint("With a final strike, you have defeated the knight. It looks at you with a mix of respect and disappointment before it collapses to the ground.")
                sleep(2)
                knightBattle = False
                knightDefeated = True
                reputation -= 20
                print(f"Your reputation has decreased. Current reputation: {reputation}")
                try:
                    playsound(f"{pathDir}/ReputationDecrease.mp3", block=False)
                except:
                    pass
                time.sleep(3)
    if bob == True:
        print("")

def bossMessage():
    if knightBattle == True:
        knightMessageRNG = random.randint(1, 5)
        if knightMessageRNG == 1:
            print("The dungeon rumbles...")
        elif knightMessageRNG == 2:
            print("The knight emits a menacing growl...")
        elif knightMessageRNG == 3:
            print("The knight's eyes glow with an eerie light...")
        elif knightMessageRNG == 4:
            print("The knight's armor creaks as it prepares to attack...")
        elif knightMessageRNG == 5:
            print("The glowing excalibur behind the knight radiates its shining armor...")

def death():
    global day
    global reputation
    global knightBattle
    global bob
    knightBattle = False
    bob = False
    slowPrint("You have been defeated in battle, and your journey has come to an end. Your name will be remembered as a cautionary tale, a warning to those who would seek power without considering the consequences.")
    sleep(2)
    print("")
    slowPrint("...YOU DIED", 0.1)
    sleep(2)
    print("")
    print("1 - Restart")
    print("2 - Back to Title Screen")
    print("")
    answered = False
    while answered == False:
        userInput = input("> ")
        if userInput == "1":
            answered = True
            day = 1
            reputation = 1
            introduction()
        elif userInput == "2":
            answered = True
            TitleScreen()
        else:
           print("Invalid Response")

day: int = 1
reputation: int = 1
skipTime: bool = False
knightBattle: bool = False
bob: bool = False

os.system("cls" if os.name == "nt" else "clear")
print("Skip time.sleep()?")
print("1 - Yes")
print("2 - No")
answered = False
while answered == False:
    userInput = input("> ")
    if userInput == "1":
        skipTime = True
        answered = True
    elif userInput == "2":
        answered = True
    else:
        print("Invalid Response")
os.system("cls" if os.name == "nt" else "clear")
TitleScreen()
