import os
import random
from colors import colors

# skärm ränsare
def clear_screen():
    os.system('cls')


# välkoms skärmen med instruktioner
def print_start_screen():
    clear_screen()
    print(fr"""{colors.CYAN}{colors.BOLD}
____/\\\\\\\\\______/\\\\\\\\\\\\\_______/\\\\\\\\\\\___        
 __/\\\///////\\\___\/\\\/////////\\\___/\\\/////////\\\_       
  _\/\\\_____\/\\\___\/\\\_______\/\\\__\//\\\______\///__      
   _\/\\\\\\\\\\\/____\/\\\\\\\\\\\\\/____\////\\\_________     
    _\/\\\//////\\\____\/\\\/////////_________\////\\\______    
     _\/\\\____\//\\\___\/\\\_____________________\////\\\___   
      _\/\\\_____\//\\\__\/\\\______________/\\\______\//\\\__  
       _\/\\\______\//\\\_\/\\\_____________\///\\\\\\\\\\\/___ 
        _\///________\///__\///________________\///////////_____

{colors.DEFAULT}""")
    print(f"{colors.YELLOW}{colors.BOLD}Press the corresponding key to play:{colors.DEFAULT}")
    print(f"""
{colors.GREEN}[1] or [R]{colors.DEFAULT} for Rock
{colors.BLUE}[2] or [P]{colors.DEFAULT} for Paper
{colors.PURPLE}[3] or [S]{colors.DEFAULT} for Scissors

{colors.YELLOW}[N]{colors.DEFAULT} for New Game (resets the score)
{colors.RED}[Q]{colors.DEFAULT} for Quit 
""")

# dartons val
def computer_move():
    return random.choice(["ROCK", "PAPER", "SCISSORS"])

# dom olika inputs man kan göra 
def player_input(key):    
    key = key.upper()
    if key == "Q":
        return "QUIT"
    elif key == "N":
        return "NEW"
    elif key in ("1", "R"):
        return "ROCK"
    elif key in ("2", "P"):
        return "PAPER"
    elif key in ("3", "S"):
        return "SCISSORS"
    else:
        return "INVALID"

# bestemer vem som vann
def win_condition(player, computer):

    if player == computer:
        return "Tie"

    elif(player == "ROCK" and computer == "SCISSORS") or (player == "PAPER" and computer == "ROCK") or (player == "SCISSORS" and computer == "PAPER"):
        return "Win"
    else:
        return "Loss"

# skriver utt vad man valde och resultat
def print_result(player, computer, result):
    print(f"""
You chose   : {move_color(player)}

AI chose    : {move_color(computer)}
    """)

    if result == "Win":
        print(f"{colors.GREEN}{colors.BOLD}>>> DU VANN DENNA RUNDA! <<<{colors.DEFAULT}")
    elif result == "Loss":
        print(f"{colors.RED}{colors.BOLD}>>> DATORN VANN DENNA RUNDA! <<<{colors.DEFAULT}")
    else:
        print(f"{colors.YELLOW}{colors.BOLD}>>> DET BLEV OAVGJORT! <<<{colors.DEFAULT}")


# ger dom olika valen olika färger
def move_color(move):
    if move == "ROCK":
        return f"{colors.GREEN}{move}{colors.DEFAULT}"
    elif move == "PAPER":
        return f"{colors.BLUE}{move}{colors.DEFAULT}"
    elif move == "SCISSORS":
        return f"{colors.PURPLE}{move}{colors.DEFAULT}"
    return move

def print_score(wins, losses, ties, total_rounds):
    print(f"""
{colors.GREEN}Wins: {wins}{colors.DEFAULT} | {colors.RED}Losses: {losses}{colors.DEFAULT} | {colors.YELLOW}Ties: {ties}{colors.DEFAULT} | {colors.CYAN}Total rounds: {total_rounds}{colors.DEFAULT}
\nWaiting for next move...\n""")
