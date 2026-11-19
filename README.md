CSCI 1011-01 - Group Project Document
Instructor: Professor Runningen
Group Members: Sumaya Mohamed, Andre Nguyen, Theodore Bervoski


Project Name: Legends of the Text Excalibur | A Text Adventure
Project Description: This project will be about the player making a decision on their adventure with their text excalibur. They will run into a series of scenarios where the user picks on what they should do. Should the player do good actions, their reputation increases. And should the player do bad actions, their reputation decreases. In the end, after seven days, the reputation will decide the ending. 

Director Notes: 
(11/19/2026): 

(11/17/2026): Consider and utilize the feedback from the professor: Very nice update, just missing most of the documentation that's expected. One recommendation would be to make a single function that's responsible for either playing a particular MP3 or printing out a caption for the sound effect. That way you don't need "pass" in a bunch of places and you can localize the repetitive try/catch being done throughout the game. You also likely don't need to make your "scenarios" a dictionary, since a list would make indexing virtually identical. You'll likely want to change this into a custom collection of objects in the next version anyway.

(10/22/2026): We will continue and submit this as a second group project. However, I have added a new category, Concept/Ideas, where we will be posting what we want to add in the project. I will be listing additional concepts for you all to look on, especially ones that require an extensive B-Level. You are still free to add scenarios as usual.

(9/15/2026): Besides the formatting of the code, how the story itself plays out is all up to you! However, the prologue and epilogue will be decided by all of us. So feel free to make creative scenarios, even funny ones! And it does not need to align too much to both the prologue and the ending.

Resources:
Github: https://github.com/tber2301-t/CSCIPROJECT 

Timelines & Planning:
Group Project I Phase:
The prologue and the title screen will be added, which comes with the first two preset scenarios (Andre will mainly work on this part).
After the prologue, at the very end of that piece of code, a day system must be added (See Day Pseudocode Example). What this system does is act as a time system that has a random set of scenarios picked each day. The user has seven days to forge their own path (Theodore will work on the day system).
Within the day system, there should be a Random Scenario Picker. How this works is that it will pick a random scenario that we created and have the user decide on that scenario (This will constantly be updated by all of us, as we would all be making our own custom-made scenarios).
All of us will be working on each custom-made scenario, as many as we want to.
Once we have made enough scenarios, we all must gather and discuss what good, neutral, and bad ending the user should get, and all of us must agree on it.
Group Project II Phase:
While making custom scenarios is still in effect, the code must be overhauled into functions for better organization.
To implement sound effects, one must research how it can be done, especially regardless of what operating system the user is on.
Full combat system with healing and descalation options

Changelogs:
Group Project I Phase:
Version 1 (Published 9/22/2026): Added title screen and prologue to start out the game. (Contributor(s): Andre Nguyen, Sumaya Mohamed)
Version 1.5 (Published 9/25/2026): Made Scenario picker and Day cycle code (Contributors(s): Theo Berkovski, Andre Nguyen)
Version 2 (Published 9/26/2026): All Print text for Scenarios and Reputation System (Contributor(s): Sumaya Mohamed)
Version 3 (Published 9/27/2026): Combine scenario print text with scenario picker and day cycle code | (Contributor(s): Theo Berkovski, Andre Nguyen)
Final Version (Published 9/27/2026): fix semantic errors, add more scenarios, and organize printed text. (Contributor(s): Andre Nguyen)
Group Project II Phase:
Version 1 (Published 10/25/26): Put the scenarios and outcomes into a dictionary.(Contributors(s): Sumaya Mohamed)
Version 1.5 (Published 10/26/26): Updated the day system and reputation system into functions.(Contributor(s): Andre Ngyuen, Sumaya Mohamed)
Version 2 (Published 10/27/26): Added os.system, terminal clearing and imported time. (Contributor(s): Andre Nguyen)
Version 2.5 (Published 10/28/26): Added slow print and time.sleep (Contributor(s): Andre Nguyen)
Version 2.5.1 (Published 10/29/26): Researched and added sound effects. (Contributor(s): Theo Berkovski, Andre Nguyen)
Version 3 (Published 10/31/26): Added combat system and bosses. Added bob. (Contributor(s): Andre Nguyen)
Version 4 (Final Version(Published 11/1/26): Editing and making sure the sound system works.(Contributor(s): Theo Berkovski, Andre Nguyen)
Group Project III Phase:
Version 1 (Published 11/??/2026): Added more sounds, more bosses, and colored texts.

Concepts/Ideas:
This is a template
Concept/Idea Name
Suggested by: [Names]
Status: Awaiting Response/Accepted/Declined/Requires Discussions/Added/Worked on by [Name] (Percentage% Complete)
[Description of the Concept/Idea]
[Image(s) (Optional)]

Ideas must be added in the corresponding line to ensure organization. Declined concepts/ideas will be moved to the Archived category in case the ideas may be used again, but you must provide productive reason(s) for why it is declined.

If it is added, provide a version number (Ex. Added as of 01/01/26, Version 1.0).

Slow Print
Suggested by: Andre Nguyen
Status: Added
Description:
Instead of printing everything at once, it will print one letter at a time. However, if the user chooses not to wait, they can set the slowPrint to false before the game starts.

Achievement
Suggested by: Andre Nguyen
Status: On Hold
Description:
Allows players to obtain achievements through challenging events and easter eggs. Players can view these achievements by navigating to the menu and selecting achievements. 

Fighting Mechanics
Suggested by: Andre Nguyen
Status: Added
Description:
On some events, the player will be forced to fight an enemy depending on what situation they are going into. 

Toolbox:

This is where all the pseudocodes are to be used. However, you MUST translate these to python to at least understand what’s going on.

Scenario Pseudocode Example:

answered = False
print(“Which option will you choose?”) 
print(“1 - Option 1”)
print(“2 - Option 2”)
while (answered == False) # This loop will repeat until answered = True
{
	userInput = input()
if (input == “1”)
{
	print(“You chose Option 1”)
	answered = True # This variable allows the program to escape the loop
}
else if (userInput == “2”)
{
	print(“You chose Option 2”)
	answered = True
}
else # If any other answer, it will print “Invalid Response”
{
	print(“Invalid Response”)
}
}
print(“Press ENTER to continue”) # Required
input() # Allows the user to press enter if they are ready. Required

Reputation System Pseudocode Example:

reputation = 0 # This important variable will be at the very top of the code.
...
if (userInput == “1”)
{
	print(“You did something bad”)
reputation -= 10
print(“Your reputation has decreased. Current reputation: “ + str(reputation)) # Required
}
else if (userInput == “2”)
{
	print(“You did something good”)
	reputation += 10
	print(“Your reputation has increased! Current reputation: “ + str(reputation)) # Required
}
else if (userInput == “3”)
{
	print(“You did nothing”)
	print(“Your reputation has not changed.”) # Required
}

Random Scenario Picker Pseudocode Example:

scenarioPicker = pickRandomNumber(1, 21)
if (scenarioPicker == 1)
{
	# Scenario 1 (See Scenario Pseudocode Example)
}
else if (scenarioPicker == 2)
{
	# Scenario 2 (See Scenario Pseudocode Example)
}
else
{
	# Scenario 3 (See Scenario Pseudocode Example)
}

Day Pseudocode Example:

day = 1  # This important variable will be at the very top of the code.
...
while (day != 7)
{
	print(“Day “ + day) 
	print(“----------------------------”)
	numberOfScenario = pickRandomNumber(3, 5) # Picks a random number of how many scenarios will the user encounter on this day
	scenarioEncountered = 0
	while (scenarioEncountered != numberOfScenario)
	{
		# See Random Scenario Picker Pseudocode Example
		scenarioEncountered += 1
	}
	day += 1
}


	



