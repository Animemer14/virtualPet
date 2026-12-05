from virtualPetClass import VirtualPet

"""
This module is meant to be used along with the VirtualPet class that I made.
It contains functions used in the main file of the game.
"""

class Menu:
    """
    A class representing a menu for interacting with a virtual pet.
    """

    def createPet():
        name = input("Enter your pet's name: ")
        species = input("Enter your pet's species: ")
        pet = VirtualPet(name, species)
        print(f"Your pet is a {pet.species} named {pet.name}.")
        return pet

    def displayMenu():
        print("1. Feed your pet")
        print("2. Play with your pet")
        print("3. Show your pet's info")
        print("4. Exit")

    def handleChoice(pet, choice):
        if choice == "1":
            pet.feed()
            print(f"You fed {pet.name}. {pet.name}'s hunger is now {pet.hunger}.")
        elif choice == "2":
            pet.randomNumberGame()
            print(f"You played with {pet.name}. {pet.name}'s happiness is now {pet.happiness}.")
        elif choice == "3":
            pet.printInfo()
        elif choice == "4":
            print("Exiting the game.")
            return False
        else:
            print("Invalid choice. Please try again.")
        return True