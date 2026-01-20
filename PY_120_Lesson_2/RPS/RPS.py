import random

class Player:
    CHOICES = ('rock', 'paper', 'scissors')

    def __init__(self, player_type):
        self._player_type = player_type.lower()
        self.move = None
        self._score = 0

    def _is_human(self):
        return self._player_type == 'human'

    def choose(self):
        if self._is_human():
            prompt = 'Please choose rock, paper, or scissors: '

            while True:
                choice = input(prompt).lower()
                if choice in Player.CHOICES:
                    break

                print(f'Sorry, {choice} is not valid')

            self.move = choice

        else:
            self.move = random.choice(Player.CHOICES)


class Move:
    def __init__(self):
        # This seems like we need something to keep track
        # of the choice... a move object can be "paper", "rock" or "scissors"
        pass

class Rule:
    def __init__(self):
        # not sure what the "state" of a rule object should be
        pass

    # not sure where "compare" goes yet
    def compare(self, move1, move2):
        pass

class RPSGame:
    Game_log = {}
    COUNTER = 1
    def game_history(self, action):
        RPSGame.Game_log[RPSGame.COUNTER] = action
        RPSGame.COUNTER += 1

    def display_game_history(self):
        print('Game log:')
        for move_number, action in RPSGame.Game_log.items():
            print(f'Move number {move_number} was {action}')

    def __init__(self):
        self._human = Player('human')
        self._computer = Player('computer')

    def _display_welcome_message(self):
        print('Welcome to Rock Paper Scissors!')

    def _display_goodbye_message(self):
        print('Thanks for playing Rock Paper Scissors. Goodbye!')

    def _display_winner(self):
        human_move = self._human.move
        self.game_history(human_move)
        computer_move = self._computer.move
        self.game_history(computer_move)
        print(f'You chose: {human_move}')
        print(f'The computer chose: {computer_move}')

        if ((human_move == 'rock' and computer_move == 'scissors') or
            (human_move == 'paper' and computer_move == 'rock') or
            (human_move == 'scissors' and computer_move == 'paper')):

            print('You win!')
            self._human._score += 1
        elif ((computer_move == 'rock' and human_move == 'scissors') or
              (computer_move == 'paper' and human_move == 'rock') or
              (computer_move == 'scissors' and human_move == 'paper')):
            self._computer._score += 1
            print(f'Computer wins! Computer score is {self._computer._score}')
        else:
            print("It's a tie")        

    def play(self):
        self._display_welcome_message()

        while True:
            self._human.choose()
            self._computer.choose()
            self._display_winner()
            self.display_game_history()
            if not self._play_again():
                break

        self._display_goodbye_message()

    def _play_again(self):
        if self._human._score == 5:
            print("You've reached 5 wins and won, the game is over!")
            return False
        elif self._computer._score == 5:
            print("Computer has reached 5 wins and you've lost, the game is over!")
            return False
        else:
            print(f'Human score is {self._human._score}, Computer score is {self._computer._score}. First to five wins. Next game starts now!')
            return True

        # answer = input('Would you like to play again? (y/n) ')
        # return answer.lower().startswith('y')

RPSGame().play()