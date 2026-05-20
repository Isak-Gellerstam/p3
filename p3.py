# Gör ett sten, sax & påse-spel. Spelet får inte använda input() utan du ska använda 
# getwch(). Du ska även se till att spelet är helt buggfritt. 
# Använd allt du lärt dig hittills i kursen: getwch, färger, randint, funktioner samt 
# moduler, etc. Spelet ska ha en startskärm med speltitel och instruktioner som visas varje 
# gång man startar/startar om spelet.

# INSTRUKTIONER
# 1. Skriv en projektplan i filen nedan eller i milanote
# 2. Fundera ut hur du vill att spelet ska se ut (ta inspiration från mig nedan om du vill)
# 3. Variabel-, modul-, metod- & funktionsnamn ska vara på engelska, men instruktioner & 
# kommentarer får vara på svenska
# 4. Det ska finnas en startskärm som visas varje gång man börjar spela
# 5. Man ska kunna spela med 1-3 eller R, P, S-bokstäver (Rock, Paper, Scissors) 
# 6. Det ska finnas räknare som visar hur många gånger man vunnit, förlorat, 
# spelat oavgjort och totalt antal ronder
# 7. Gör så man kan avsluta och starta om spelet närsomhelst (med t.ex. tangent 'N' 
# för nytt spel & 'Q' för avslut)
# 8. Spelet får inte krasha om man trycker på fel bokstav (Viktigt!)
# 9. FÖR HÖGRE BETYG: Organisera koden så spelets huvuddel är i en fil medan alla funktioner 
# ligger i en separat modulfil



from colors import colors
from msvcrt import getwch
import modules as mod

# ser till att alt börgar på noll
wins = 0
losses = 0
ties = 0
total_rounds = 0

mod.print_start_screen()

while True:
    key = getwch()

    choice = mod.player_input(key)
    
    if choice == "QUIT":
        break

    elif choice == "NEW":      #nollsteller scoren och börgar om på nytt
        wins = 0
        losses = 0
        ties = 0
        total_rounds = 0
        mod.print_start_screen()
        mod.print_score(wins, losses, ties, total_rounds)
        continue

    elif choice in ["ROCK", "PAPER", "SCISSORS"]:

        computer_choice = mod.computer_move()
        
        result = mod.win_condition(choice, computer_choice)

        if result == "Win":
            wins += 1
        elif result == "Loss":
            losses += 1
        elif result == "Tie":
            ties += 1

        total_rounds += 1

        mod.clear_screen()
        mod.print_start_screen()
        mod.print_result(choice, computer_choice, result)
        mod.print_score(wins, losses, ties, total_rounds)

    else:
        print(f"{colors.RED}Invalid choice{colors.DEFAULT}")
        continue
