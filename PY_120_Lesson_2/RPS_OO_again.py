import random
def display_welcome():
    print("Welcome to RPS, OO edition!")

def display_goodbye():
    print('Thanks for playing!')

class Human:
    choices = ['rock', 'paper', 'scissor']
    def __init__(self):
        self.wins = 0

    def choose(self):
        print('Rock, paper, or scissor?')
        self.move = input().casefold()

class Computer:
    choices = ['rock', 'paper', 'scissor']
    def __init__(self):
        self.wins = 0

    def choose(self):
        self.move = random.choice(Computer.choices)

class RPSGame:
    def __init__(self):
        self._human = Human()
        self._computer = Computer()

    def evaluate(self, result):
        if result == 'human wins':
            self._human.wins +=1
            print(f'You win! Score is you: {self._human.wins}, computer: {self._computer.wins}')
        elif result == 'computer wins':
            self._computer.wins +=1
            print(f'You lose! Score is you: {self._human.wins}, computer: {self._computer.wins}')
        elif result == 'tie':
             print(f'You tied! Score is you: {self._human.wins}, computer: {self._computer.wins}')

    def compare(self):
        if (self._human.move == 'rock' and self._computer.move == 'scissor') or (self._human.move == 'scissor' and self._computer.move == 'paper') or ((self._human.move == 'paper' and self._computer.move == 'rock')):
            self.evaluate('human wins')
                
        if (self._human.move == 'rock' and self._computer.move == 'paper') or (self._human.move == 'scissor' and self._computer.move == 'rock') or ((self._human.move == 'paper' and self._computer.move == 'scissor')):
            self.evaluate('computer wins')

        if (self._human.move == 'rock' and self._computer.move == 'rock') or (self._human.move == 'scissor' and self._computer.move == 'scissor') or ((self._human.move == 'paper' and self._computer.move == 'paper')):
            self.evaluate('tie')

    def play(self):
        display_welcome()
        while self._human.wins <= 4 and self._computer.wins <= 5:
            self._human.choose()
            self._computer.choose()
            self.compare()
        display_goodbye()

Game = RPSGame()
Game.play()