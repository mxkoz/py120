import random
class GuessingGame:
    MAGIC_NUMBER = random.randrange(0,101,1)
    def __init__(self):
        self.guesses_remaining = 7
    
    def play(self):
        while self.guesses_remaining:
            print(f'You have {self.guesses_remaining} guesses remaining')
            print(f'Enter a number between 1 and 100')
            guess = int(input())
            if guess < GuessingGame.MAGIC_NUMBER:
                print(f'Your guess is too low')
                self.guesses_remaining -= 1
            
            if guess > GuessingGame.MAGIC_NUMBER:
                print(f'Your guess is too high')
                self.guesses_remaining -= 1

            if self.guesses_remaining == 0:
                print('Sorry, you are all out of guesses. You lose!')
                break

            if guess == GuessingGame.MAGIC_NUMBER:
                print(f'You won! Thats the number!')
                break

game = GuessingGame()
game.play()

#Generate and store a magic # as a static variable
#Play is the only function, I think?
#guesses remaining is a state
#
