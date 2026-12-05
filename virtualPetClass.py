import time
import random

class VirtualPet:
    """
    A class representing a virtual pet with attributes for name, species, hunger, and happiness.
    """
    def __init__(self, name, species):
        self.name = name
        self.species = species
        self.hunger = 0
        self.happiness = 0
        self.lastFed = time.time()
        self.lastPlayed = time.time()

    @property
    def hunger(self):
        return self._hunger

    @hunger.setter # Ensures that the hunger value stays between 0 and 10, inclusive.
    def hunger(self, value):
        self._hunger = max(0, min(10, value))

    @property
    def happiness(self):
        return self._happiness

    @happiness.setter # Ensures that the happiness value stays between 0 and 10, inclusive.
    def happiness(self, value):
        self._happiness = max(0, min(10, value))

    def randomNumberGame(self):
        print("Playing a game with your pet!")
        wonGame = False
        for x in range(3):
            number = random.randint(1, 5)
            guess = int(input("Guess a number between 1 and 5: "))
            if guess == number:
                print("You guessed correctly! Your pet is happy!")
                break
            else:
                print(f"Wrong guess! The correct number was {number}.")
        if wonGame:
            self.happiness += 2
        else:
            self.happiness += 1

    def feed(self, foodVal = 2):
        self.hunger += foodVal

    def printInfo(self):
        print("name: " + self.name)
        print("species: " + self.species)
        hungerBar = "Hunger: "
        for x in range(self.hunger):
            hungerBar += "@"
        for y in range(10 - self.hunger):
            hungerBar += "~"
        print(hungerBar)
        happinessBar = "Happiness: "
        for x in range(self.happiness):
            happinessBar += "@"
        for y in range(10 - self.happiness):
            happinessBar += "~"
        print(happinessBar)

    def update(self):
        currentTime = time.time()
        DECAY_INTERVAL = 60

        fedIntervals = int((currentTime - self.lastFed) // DECAY_INTERVAL)
        if fedIntervals:
            self.hunger -= fedIntervals
            self.lastFed += fedIntervals * DECAY_INTERVAL

        playedIntervals = int((currentTime - self.lastPlayed) // DECAY_INTERVAL)
        if playedIntervals:
            self.happiness -= playedIntervals
            self.lastPlayed += playedIntervals * DECAY_INTERVAL

        timeSinceFed = currentTime - self.lastFed
        if timeSinceFed >= 10:
            self.hunger -= 1
            self.lastFed = currentTime

        timeSincePlayed = currentTime - self.lastPlayed
        if timeSincePlayed >= 10:
            self.happiness -= 1
            self.lastPlayed = currentTime