import os
import random

def clear_screen():
    os.system('cls')

def print_start_screen():
    clear_screen()
    print(r"""
____/\\\\\\\\\______/\\\\\\\\\\\\\_______/\\\\\\\\\\\___        
 __/\\\///////\\\___\/\\\/////////\\\___/\\\/////////\\\_       
  _\/\\\_____\/\\\___\/\\\_______\/\\\__\//\\\______\///__      
   _\/\\\\\\\\\\\/____\/\\\\\\\\\\\\\/____\////\\\_________     
    _\/\\\//////\\\____\/\\\/////////_________\////\\\______    
     _\/\\\____\//\\\___\/\\\_____________________\////\\\___   
      _\/\\\_____\//\\\__\/\\\______________/\\\______\//\\\__  
       _\/\\\______\//\\\_\/\\\_____________\///\\\\\\\\\\\/___ 
        _\///________\///__\///________________\///////////_____

        
Press the corresponding key to play:

[1] or [R] for Rock
[2] or [P] for Paper
[3] or [S] for Scissors

[N] for New Game (resets the score)
[Q] for Quit 

""")

def computer_move():
    return random.choice(["ROCK", "PAPER", "SCISSORS"])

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

def win_condition(player, computer):

    if player == computer:
        return "Tie"

    elif(player == "ROCK" and computer == "SCISSORS") or (player == "PAPER" and computer == "ROCK") or (player == "SCISSORS" and computer == "PAPER"):
        return "Win"
    else:
        return "Loss"

def print_result(player, computer, result):
    print(f"""
You chose        : {player}
Computer chose   : {computer}
    """)

    if result == "Win":
        print(">>> DU VANN DENNA RUNDA! <<<")
    elif result == "Loss":
        print(">>> DATORN VANN DENNA RUNDA! <<<")
    else:
        print(">>> DET BLEV OAVGJORT! <<<")

def print_score(wins, losses, ties, total_rounds):
    print(f"""
Wins: {wins} | Losses: {losses} | Ties: {ties} | Total rounds: {total_rounds}
\n\nWaiting for next move...""")