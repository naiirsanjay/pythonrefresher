'''
Project: Pythin Adventure Game with GitHub Copilot
Author: Sanjay Nair
This is an application that creates different paths based on multiple choices made by the player.
'''

def start_game():
    # ask for player name
    player_name = input("Enter your name, adventurer: ")
    print(f"Welcome, {player_name}, to the Pythin Adventure Game with GitHub Copilot!")
    
    # player choose dense forest or mysterious cave
    while True:
        choice1 = input("You find yourself at a crossroads. Do you want to enter the (1) Dense Forest or (2) Mysterious Cave? Enter 1 or 2 (or 'exit' to quit): ")

        if choice1.lower() == 'exit':
            print("Thank you for playing! Goodbye!")
            break

        # create a list of paths for forest adventure
        if choice1 == '1':
            forest_path()
        elif choice1 == '2':
            cave_path()
            
def forest_path():
    print("You chose to enter the Dense Forest.")
    choice2 = input("As you walk deeper, you encounter a wild beast. Do you want to (1) Fight the beast, (2) Run away, or (3) Climb a tree for safety? Enter 1, 2, or 3: ")
    
    if choice2 == '1':
        print("You bravely fought the beast and emerged victorious!")
        choice3 = input("Do you want to (1) Search the area for more loot, or (2) Open the treasure chest? Enter 1 or 2: ")
        if choice3 == '1':
            print("You found a hidden stash of gems in the bushes!")
        elif choice3 == '2':
            print("You opened the treasure chest and found it filled with gold!")
            choice4 = input("Do you want to (1) Take the treasure and leave, or (2) Explore the forest further? Enter 1 or 2: ")
            if choice4 == '1':
                print("You took the treasure and left the forest, becoming a wealthy adventurer!")
            elif choice4 == '2':
                print("You decided to explore further and discovered a hidden village of friendly creatures.")
            else:
                print("Invalid choice. The adventure ends here.")
        else:
            print("Invalid choice. The adventure ends here.")
    elif choice2 == '2':
        print("You ran away safely but got lost in the forest. After hours of wandering, you finally found your way back to the crossroads.")
        choice3 = input("Do you want to (1) Try to find the cave now, or (2) Go back home? Enter 1 or 2: ")
        if choice3 == '1':
            print("You found the cave and discovered ancient artifacts!")
        elif choice3 == '2':
            print("You decided to go back home, safe but without adventure.")
        else:
            print("Invalid choice. The adventure ends here.")
    elif choice2 == '3':
        print("You climbed a tree and watched the beast pass by. From your vantage point, you spotted a hidden path leading deeper into the forest.")
        choice3 = input("Do you want to (1) Follow the hidden path, or (2) Climb down and return to the crossroads? Enter 1 or 2: ")
        if choice3 == '1':
            print("You followed the hidden path and found a magical spring that grants wishes!")
        elif choice3 == '2':
            print("You climbed down and returned to the crossroads, pondering your next move.")
        else:
            print("Invalid choice. The adventure ends here.")
    else:
        print("Invalid choice. The adventure ends here.")


def cave_path():
    print("You chose to enter the Mysterious Cave.")
    choice2 = input("Inside the cave, you find two tunnels. Do you want to go (1) Left or (2) Right? Enter 1 or 2: ")
    
    if choice2 == '1':
        print("You went left and encountered a sleeping dragon.")
        choice3 = input("Do you want to (1) Sneak past the dragon, (2) Try to steal some treasure, or (3) Wake the dragon? Enter 1, 2, or 3: ")
        if choice3 == '1':
            print("You successfully sneaked past the dragon and found an exit leading to a beautiful valley.")
        elif choice3 == '2':
            print("The dragon woke up and chased you out of the cave! You barely escaped with your life.")
        elif choice3 == '3':
            print("The dragon was friendly! It shared its treasure with you and became your ally.")
        else:
            print("Invalid choice. The adventure ends here.")
    elif choice2 == '2':
        print("You went right and found a deep underground lake.")
        choice3 = input("Do you want to (1) Swim across the lake, (2) Build a raft, or (3) Explore around the lake? Enter 1, 2, or 3: ")
        if choice3 == '1':
            print("You swam across the lake and discovered a hidden chamber filled with ancient relics.")
        elif choice3 == '2':
            print("Your raft sank! You had to swim back to shore, but you found a map leading to more adventures.")
        elif choice3 == '3':
            print("Exploring around the lake, you found a secret passage that led you out of the cave safely.")
        else:
            print("Invalid choice. The adventure ends here.")
    else:
        print("Invalid choice. The adventure ends here.")

# Call the function to start the game
start_game()