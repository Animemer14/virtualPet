from virtualPetClass import VirtualPet
from virtualPetMenu import Menu

"""
This module runs the virtual pet game that I made in the other files.
"""

def main(pet):
    while True:
        Menu.displayMenu()
        choice = input("Enter your choice: ")
        if not Menu.handleChoice(pet, choice):
            break

pet = Menu.createPet()
main(pet)