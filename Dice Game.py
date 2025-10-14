#Note: The Dice Game right below is a updated version the the older dice game I made.
# The older dice game's code is accessable at the bottom of the document.

# DICE GAME
#===========

#Title Screen
#`````````````
print(" █▀▄ █ █▀▀ █▀▀   █▀▀ ▄▀█ █▀▄▀█ █▀▀")
print(" █▄▀ █ █▄▄ ██▄   █▄█ █▀█ █ ▀ █ ██▄")
import random
rules = ("The Rules\n``````````\nThe players roll two 6-sided dice each and get points depending on what they roll.\nThere are 5 rounds in a game. In each round, each player rolls the two dice.\n\
The points rolled on each player’s dice are added to their score.\n\
If the total is an even number, an additional 10 points are added to their score.\nIf the total is an odd number, 5 points are subtracted from their score.\n\
If they roll a double, they get to roll one extra die and get the number of points rolled added to their score.\n\
The person with the highest score at the end of the 5 rounds wins.\n\
If both players have the same score at the end of the 5 rounds, they each roll 1 die and whoever gets the highest score wins.")
loop = 1
player1_score = 0
player2_score = 0

#Login
#`````
print("Dice Game")
print("`````````")
print("In order to play this game, two players need to login")
loop = 1
while loop == 1:#this s the
    name1 = input("Enter your username\n|")
    password = input("Enter the password\n|")
    if password == password:
        print("Access granted for ", name1)
        loop = 0
    else:
        print("Wrong password, try again")

loop = 1
while loop == 1:#this is the login for player two
    name2 = input("Enter your username\n|")
    password = input("Enter the password\n|")
    if password == password:
        print("Access granted for ", name2)
        loop = 0
    else:
        print("Wrong password, try again")

#Round 1
#```````
print("\nRound 1")
print("```````")
#Player 1 round
loop = 1
while loop == 1:
    choice = input("What do you want to do?\nEnter answer here\n|")
    if choice == ("roll"):#if player chooses to roll dice
        print("Rolling dice...")
        dice1 = random.randint(1, 6)#dice 1 being rolled
        dice2 = random.randint(1, 6)#dice 2 being rolled
        print("You got", dice1, "and", dice2, "!")#result of roll
        loop = 0

if ((dice1 + dice2) % 2) == 0:#if the roll is even
    player1_score = dice1 + dice2 + 10#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player1_score = player1_score + dice1
                loop = 0
                print("You got", dice1)
                print("Now it is", (name2), "turn to roll the dice")
    else:
        loop = 0
        print("Now it is",(name2), "turn to roll the dice")

if ((dice1 + dice2) % 2) == 1:#if the roll is odd
    player1_score = dice1 + dice2 - 5#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player1_score = player1_score + dice1
                loop = 0
                print("You got", dice1)
                print("Now it is", (name2), "turn to roll the dice")
    else:
        loop = 0
        print("Now it is",(name2), "turn to roll the dice")
#Player 2 round
loop = 1
while loop == 1:
    choice = input("What do you want to do?\nEnter answer here\n|")
    if choice == ("roll"):#if player chooses to roll dice
        print("Rolling dice...")
        dice1 = random.randint(1, 6)#dice 1 being rolled
        dice2 = random.randint(1, 6)#dice 2 being rolled
        print("You got", dice1, "and", dice2, "!")#result of roll
        loop = 0

if ((dice1 + dice2) % 2) == 0:#if the roll is even
    player2_score = dice1 + dice2 + 10#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player2_score = player2_score + dice1
                loop = 0
                print("You got", dice1)
    else:
        loop = 0

if ((dice1 + dice2) % 2) == 1:#if the roll is odd
    player2_score = dice1 + dice2 - 5#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player2_score = player2_score + dice1
                loop = 0
                print("You got", dice1)
    else:
        loop = 0
#End of round
if player1_score < 0:
    player1_score = 0
elif player2_score < 0:
    player2_score = 0
print("It is now the end of round 1\nHere are your scores")
print(name1, " ", player1_score)
print(name2, " ", player2_score)


#Round 2
#```````
print("\nRound 2")
print("```````")
#Player 1 round
loop = 1
while loop == 1:
    choice = input("What do you want to do?\nEnter answer here\n|")
    if choice == ("roll"):#if player chooses to roll dice
        print("Rolling dice...")
        dice1 = random.randint(1, 6)#dice 1 being rolled
        dice2 = random.randint(1, 6)#dice 2 being rolled
        print("You got", dice1, "and", dice2, "!")#result of roll
        loop = 0

if ((dice1 + dice2) % 2) == 0:#if the roll is even
    player1_score = dice1 + dice2 + 10#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player1_score = player1_score + dice1
                loop = 0
                print("You got", dice1)
                print("Now it is", (name2), "turn to roll the dice")
    else:
        loop = 0
        print("Now it is",(name2), "turn to roll the dice")

if ((dice1 + dice2) % 2) == 1:#if the roll is odd
    player1_score = dice1 + dice2 - 5#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player1_score = player1_score + dice1
                loop = 0
                print("You got", dice1)
                print("Now it is", (name2), "turn to roll the dice")
    else:
        loop = 0
        print("Now it is",(name2), "turn to roll the dice")
#Player 2 round
loop = 1
while loop == 1:
    choice = input("What do you want to do?\nEnter answer here\n:")
    if choice == ("roll"):#if player chooses to roll dice
        print("Rolling dice...")
        dice1 = random.randint(1, 6)#dice 1 being rolled
        dice2 = random.randint(1, 6)#dice 2 being rolled
        print("You got", dice1, "and", dice2, "!")#result of roll
        loop = 0

if ((dice1 + dice2) % 2) == 0:#if the roll is even
    player2_score = dice1 + dice2 + 10#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player2_score = player2_score + dice1
                loop = 0
                print("You got", dice1)
    else:
        loop = 0

if ((dice1 + dice2) % 2) == 1:#if the roll is odd
    player2_score = dice1 + dice2 - 5#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player2_score = player2_score + dice1
                loop = 0
                print("You got", dice1)
    else:
        loop = 0
#End of round
if player1_score < 0:
    player1_score = 0
elif player2_score < 0:
    player2_score = 0
print("It is now the end of round 2\nHere are your scores")
print(name1, " ", player1_score)
print(name2, " ", player2_score)


#Round 3
#```````
print("\nRound 3")
print("```````")
#Player 1 round
loop = 1
while loop == 1:
    choice = input("What do you want to do?\nEnter answer here\n|")
    if choice == ("roll"):#if player chooses to roll dice
        print("Rolling dice...")
        dice1 = random.randint(1, 6)#dice 1 being rolled
        dice2 = random.randint(1, 6)#dice 2 being rolled
        print("You got", dice1, "and", dice2, "!")#result of roll
        loop = 0

if ((dice1 + dice2) % 2) == 0:#if the roll is even
    player1_score = dice1 + dice2 + 10#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player1_score = player1_score + dice1
                loop = 0
                print("You got", dice1)
                print("Now it is", (name2), "turn to roll the dice")
    else:
        loop = 0
        print("Now it is",(name2), "turn to roll the dice")

if ((dice1 + dice2) % 2) == 1:#if the roll is odd
    player1_score = dice1 + dice2 - 5#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player1_score = player1_score + dice1
                loop = 0
                print("You got", dice1)
                print("Now it is", (name2), "turn to roll the dice")
    else:
        loop = 0
        print("Now it is",(name2), "turn to roll the dice")
#Player 2 round
loop = 1
while loop == 1:
    choice = input("What do you want to do?\nEnter answer here\n|")
    if choice == ("roll"):#if player chooses to roll dice
        print("Rolling dice...")
        dice1 = random.randint(1, 6)#dice 1 being rolled
        dice2 = random.randint(1, 6)#dice 2 being rolled
        print("You got", dice1, "and", dice2, "!")#result of roll
        loop = 0

if ((dice1 + dice2) % 2) == 0:#if the roll is even
    player2_score = dice1 + dice2 + 10#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player2_score = player2_score + dice1
                loop = 0
                print("You got", dice1)
    else:
        loop = 0

if ((dice1 + dice2) % 2) == 1:#if the roll is odd
    player2_score = dice1 + dice2 - 5#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player2_score = player2_score + dice1
                loop = 0
                print("You got", dice1)
    else:
        loop = 0
#End of round
if player1_score < 0:
    player1_score = 0
elif player2_score < 0:
    player2_score = 0
print("It is now the end of round 3\nHere are your scores")
print(name1, " ", player1_score)
print(name2, " ", player2_score)


#Round 4
#```````
print("\nRound 4")
print("```````")
#Player 1 round
loop = 1
while loop == 1:
    choice = input("What do you want to do?\nEnter answer here\n|")
    if choice == ("roll"):#if player chooses to roll dice
        print("Rolling dice...")
        dice1 = random.randint(1, 6)#dice 1 being rolled
        dice2 = random.randint(1, 6)#dice 2 being rolled
        print("You got", dice1, "and", dice2, "!")#result of roll
        loop = 0

if ((dice1 + dice2) % 2) == 0:#if the roll is even
    player1_score = dice1 + dice2 + 10#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player1_score = player1_score + dice1
                loop = 0
                print("You got", dice1)
                print("Now it is", (name2), "turn to roll the dice")
    else:
        loop = 0
        print("Now it is",(name2), "turn to roll the dice")

if ((dice1 + dice2) % 2) == 1:#if the roll is odd
    player1_score = dice1 + dice2 - 5#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player1_score = player1_score + dice1
                loop = 0
                print("You got", dice1)
                print("Now it is", (name2), "turn to roll the dice")
    else:
        loop = 0
        print("Now it is",(name2), "turn to roll the dice")
#Player 2 round
loop = 1
while loop == 1:
    choice = input("What do you want to do?\nEnter answer here: ")
    if choice == ("roll"):#if player chooses to roll dice
        print("Rolling dice...")
        dice1 = random.randint(1, 6)#dice 1 being rolled
        dice2 = random.randint(1, 6)#dice 2 being rolled
        print("You got", dice1, "and", dice2, "!")#result of roll
        loop = 0

if ((dice1 + dice2) % 2) == 0:#if the roll is even
    player2_score = dice1 + dice2 + 10#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player2_score = player2_score + dice1
                loop = 0
                print("You got", dice1)
    else:
        loop = 0

if ((dice1 + dice2) % 2) == 1:#if the roll is odd
    player2_score = dice1 + dice2 - 5#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player2_score = player2_score + dice1
                loop = 0
                print("You got", dice1)
    else:
        loop = 0
#End of round
if player1_score < 0:
    player1_score = 0
elif player2_score < 0:
    player2_score = 0
print("It is now the end of round 4\nHere are your scores")
print(name1, " ", player1_score)
print(name2, " ", player2_score)


#Round 5
#```````
print("\nRound 5")
print("```````")
#Player 1 round
loop = 1
while loop == 1:
    choice = input("What do you want to do?\nEnter answer here\n|")
    if choice == ("roll"):#if player chooses to roll dice
        print("Rolling dice...")
        dice1 = random.randint(1, 6)#dice 1 being rolled
        dice2 = random.randint(1, 6)#dice 2 being rolled
        print("You got", dice1, "and", dice2, "!")#result of roll
        loop = 0

if ((dice1 + dice2) % 2) == 0:#if the roll is even
    player1_score = dice1 + dice2 + 10#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player1_score = player1_score + dice1
                loop = 0
                print("You got", dice1)
                print("Now it is", (name2), "turn to roll the dice")
    else:
        loop = 0
        print("Now it is",(name2), "turn to roll the dice")

if ((dice1 + dice2) % 2) == 1:#if the roll is odd
    player1_score = dice1 + dice2 - 5#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player1_score = player1_score + dice1
                loop = 0
                print("You got", dice1)
                print("Now it is", (name2), "turn to roll the dice")
    else:
        loop = 0
        print("Now it is",(name2), "turn to roll the dice")
#Player 2 round
loop = 1
while loop == 1:
    choice = input("What do you want to do?\nEnter answer here\n|")
    if choice == ("roll"):#if player chooses to roll dice
        print("Rolling dice...")
        dice1 = random.randint(1, 6)#dice 1 being rolled
        dice2 = random.randint(1, 6)#dice 2 being rolled
        print("You got", dice1, "and", dice2, "!")#result of roll
        loop = 0

if ((dice1 + dice2) % 2) == 0:#if the roll is even
    player2_score = dice1 + dice2 + 10#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player2_score = player2_score + dice1
                loop = 0
                print("You got", dice1)
    else:
        loop = 0

if ((dice1 + dice2) % 2) == 1:#if the roll is odd
    player2_score = dice1 + dice2 - 5#determines score of player
    if dice1 == dice2:#if player rolls a double
        loop = 1
        while loop == 1:
            choice = input("Because you rolled a double you get an extra roll\\n[roll]\nEnter answer here\n|")
            if choice == ("roll"):
                print("Rolling dice...")
                dice1 = random.randint(1, 6)
                player2_score = player2_score + dice1
                loop = 0
                print("You got", dice1)
    else:
        loop = 0
#End of round
if player1_score < 0:
    player1_score = 0
elif player2_score < 0:
    player2_score = 0
print("It is now the end of round 5\nHere are your scores")
print(name1, " ", player1_score)
print(name2, " ", player2_score)


#Bonus Round/Endgame#if the game ends in a tie, one final round will be played to determine the winner
#```````````````````#else the game will just congratrulate the winner and save the data
if player1_score == player2_score:
    print("Because both players have the same score, one final round will be played to determine the winner\nGood Luck!")
    while player1_score == player2_score: #the inputs are called endgame as this piece of code is sepaerate to the other code
        endgame_choice1 = input("What do you want to do player 1?\nEnter answer here\n|")
        endgame_choice2 = input("What do you want to do player 2?\nEnter answer here\n|")
        if endgame_choice1 == ("roll") and endgame_choice2 == ("roll"):#if players chooses to roll dice
            print("Rolling dice...")
            dice1 = random.randint(1, 6)#dice 1 being rolled
            dice2 = random.randint(1, 6)#dice 1 being rolled
            print("You got", dice1, "!", name1)#result of roll
            print("You got", dice2, "!", name2)#result of roll
            player1_score = player1_score + dice1
            player2_score = player2_score + dice2
    if player1_score > player2_score:
        print("The winner game is", name1, "at a score of", player1_score)
    if player2_score > player1_score:
        print("The winner of the game is", name2, "at a score of", player2_score)
else:
    if player1_score > player2_score:
        print("The winner of the game is", name1, "at a score of", player1_score)
    if player2_score > player1_score:
        print("The winner of the game is", name2, "at a score of", player2_score)

loop = 1
while loop == 1:
    input("press enter to end the game")
    exit()
    loop = 0
    
#DICE GAME
#=========
#Quick note: 1 means on or true and 0 means off or false``````````````````

#Login to the dice game:
#=======================
#login data and variables
#````````````````````````
player1_username_set = ("Player1")#this is player1 useraname that is saved in the code
player1_password_set = ("password")#this is player1 password that is saved in the code
player2_username_set = ("Player2")#this is player2 useraname that is saved in the code
player2_password_set = ("password")#this is player2 password that is saved in the code
player1_login_active = 1 #this tells us if the player1 login interface is on or off
player2_login_active = 0 #this tells us if the player2 login interface is on or off

#this is the player1 login interface
#```````````````````````````````````
while player1_login_active == 1:
    player1_username_guess = input("Enter the username: ")
    player1_password_guess = input("Enter the password: ")
    if player1_username_guess == player1_username_set and player1_password_guess == player1_password_set:
        print("Access granted for player1!\nNow Player2 will need to login\n")
        player1_login_active = 0
        player2_login_active = 1
    else:
        print("That did not work, try again")
       
#This is player2 login interface
#```````````````````````````````
while player2_login_active == 1:
    player2_username_guess = input("Enter the username: ")
    player2_password_guess = input("Enter the password: ")
    if player2_username_guess == player2_username_set and player2_password_guess == player2_password_set:
        print("Access granted for player2\nNow both users have logged in, you can now play!")
        player2_login_active = 0
        game_active = 1
    else:
        print("That did not work, try again")


#==========================================================================================================================================================================

#Dice Game (older version)
#==========================
import random
intro = ("Welcome to my dice game")#this is the intro
rules = ("The Rules\n``````````\nThe players roll two 6-sided dice each and get points depending on what they roll.\nThere are 5 rounds in a game. In each round, each player rolls the two dice.\n\
The points rolled on each player’s dice are added to their score.\nIf the total is an even number, an additional 10 points are added to their score.\nIf the total is an odd number, 5 points are subtracted from their score.\n\
If they roll a double, they get to roll one extra die and get the number of points rolled added to their score.\nThe person with the highest score at the end of the 5 rounds wins.\n\
If both players have the same score at the end of the 5 rounds, they each roll 1 die and whoever gets the highest score wins.")
player1_score = 0
player2_score = 0
game_active = 0
loop = 0
player1_round1_active = 0
player2_round1_active = 0
player1_round2_active = 0
player2_round2_active = 0
player1_round3_active = 0
player2_round3_active = 0
player1_round4_active = 0
player2_round4_active = 0
player1_round5_active = 0
player2_round5_active = 0

game_active = 1
print(intro)
player1_round1_active = 1
while game_active == 1:#thtis checks if game  is active
#Round1 #note:the rest of the rounds code are mostly the same as round 1 with only slight changes such as telling the player they will be be playing round ".....".
#`````` 
    while player1_round1_active == 1:#this checks if round1 is active
        choice = input("\nPlayer1, what do you want to do?\n[roll]\nEnter answer here:")
        if choice == ("roll"):
            print("Rolling dice...")
            dice1 = random.randint(1, 6)
            dice2 = random.randint(1, 6)
            if ((dice1 + dice2) % 2) == 0:
                player1_score = dice1 + dice2 + 10
                player1_round1_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer1, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player1_score = player1_score + dice3
                            loop = 0
                            print("Now it is Player2's turn to roll the dice\n")
                            player2_round1_active = 1                            
                else:
                    print("Now it is Player2's turn to roll the dice\n")
                    player2_round1_active = 1
            if ((dice1 + dice2) % 2) == 1:
                player1_score = dice1 + dice2 - 5
                player1_round1_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer1, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player1_score = player1_score + dice3
                            loop = 0
                            print("Now it is Player2's turn to roll the dice\n")
                            player2_round1_active = 1                            
                else:
                    print("Now it is Player2's turn to roll the dice\n")
                    player2_round1_active = 1
    while player2_round1_active == 1:#this checks if round1 is active
        choice = input("\nPlayer2, what do you want to do?\n[roll]\nEnter answer here:")
        if choice == ("roll"):
            print("Rolling dice...")
            dice1 = random.randint(1, 6)
            dice2 = random.randint(1, 6)
            if ((dice1 + dice2) % 2) == 0:
                player2_score = dice1 + dice2 + 10
                player2_round1_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer2, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player2_score = player2_score + dice3
                            loop = 0
                            print("Round 1 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                            print("Now it will be round 2\n")
                            player1_round2_active = 1                            
                else:
                    print("Round 1 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                    print("Now it will be round 2\n")
                    player1_round2_active = 1
            if ((dice1 + dice2) % 2) == 1:
                player2_score = dice1 + dice2 -5
                player2_round1_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer2, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player2_score = player2_score + dice3
                            loop = 0
                            print("Round 1 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                            print("Now it will be round 2\n")
                            player1_round2_active = 1                            
                else:
                    print("Round 1 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                    print("Now it will be round 2\n")
                    player1_round2_active = 1

#Round2
#`````` 
    while player1_round2_active == 1:#this checks if round2 is active
        choice = input("\nPlayer1, what do you want to do?\n[roll]\nEnter answer here:")
        if choice == ("roll"):
            print("Rolling dice...")
            dice1 = random.randint(1, 6)
            dice2 = random.randint(1, 6)
            if ((dice1 + dice2) % 2) == 0:
                player1_score = dice1 + dice2 + 10
                player1_round2_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer1, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player1_score = player1_score + dice3
                            loop = 0
                            print("Now it is Player2's turn to roll the dice\n")
                            player2_round2_active = 1                            
                else:
                    print("Now it is Player2's turn to roll the dice\n")
                    player2_round2_active = 1
            if ((dice1 + dice2) % 2) == 1:
                player1_score = dice1 + dice2 - 5
                player1_round2_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer1, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player1_score = player1_score + dice3
                            loop = 0
                            print("Now it is Player2's turn to roll the dice\n")
                            player2_round2_active = 1                            
                else:
                    print("Now it is Player2's turn to roll the dice\n")
                    player2_round2_active = 1
    while player2_round2_active == 1:#this checks if round2 is active
        choice = input("\nPlayer2, what do you want to do?\n[roll]\nEnter answer here:")
        if choice == ("roll"):
            print("Rolling dice...")
            dice1 = random.randint(1, 6)
            dice2 = random.randint(1, 6)
            if ((dice1 + dice2) % 2) == 0:
                player2_score = dice1 + dice2 + 10
                player2_round2_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer2, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player2_score = player2_score + dice3
                            loop = 0
                            print("Round 2 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                            print("Now it will be round 3\n")
                            player1_round3_active = 1                            
                else:
                    print("Round 2 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                    print("Now it will be round 3\n")
                    player1_round3_active = 1
            if ((dice1 + dice2) % 2) == 1:
                player2_score = dice1 + dice2 -5
                player2_round2_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer2, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player2_score = player2_score + dice3
                            loop = 0
                            print("Round 2 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                            print("Now it will be round 3\n")
                            player1_round3_active = 1                            
                else:
                    print("Round 2 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                    print("Now it will be round 3\n")
                    player1_round3_active = 1

#Round3
#`````` 
    while player1_round3_active == 1:#this checks if round3 is active
        choice = input("\nPlayer1, what do you want to do?\n[roll]\nEnter answer here:")
        if choice == ("roll"):
            print("Rolling dice...")
            dice1 = random.randint(1, 6)
            dice2 = random.randint(1, 6)
            if ((dice1 + dice2) % 2) == 0:
                player1_score = dice1 + dice2 + 10
                player1_round3_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer1, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player1_score = player1_score + dice3
                            loop = 0
                            print("Now it is Player2's turn to roll the dice\n")
                            player2_round3_active = 1                            
                else:
                    print("Now it is Player2's turn to roll the dice\n")
                    player2_round3_active = 1
            if ((dice1 + dice2) % 2) == 1:
                player1_score = dice1 + dice2 - 5
                player1_round3_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer1, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player1_score = player1_score + dice3
                            loop = 0
                            print("Now it is Player2's turn to roll the dice\n")
                            player2_round3_active = 1                            
                else:
                    print("Now it is Player2's turn to roll the dice\n")
                    player2_round3_active = 1
    while player2_round3_active == 1:#this checks if round3 is active
        choice = input("\nPlayer2, what do you want to do?\n[roll]\nEnter answer here:")
        if choice == ("roll"):
            print("Rolling dice...")
            dice1 = random.randint(1, 6)
            dice2 = random.randint(1, 6)
            if ((dice1 + dice2) % 2) == 0:
                player2_score = dice1 + dice2 + 10
                player2_round3_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer2, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player2_score = player2_score + dice3
                            loop = 0
                            print("Round 3 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                            print("Now it will be round 4\n")
                            player1_round4_active = 1                            
                else:
                    print("Round 3 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                    print("Now it will be round 4\n")
                    player1_round4_active = 1
            if ((dice1 + dice2) % 2) == 1:
                player2_score = dice1 + dice2 -5
                player2_round3_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer2, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player2_score = player2_score + dice3
                            loop = 0
                            print("Round 3 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                            print("Now it will be round 4\n")
                            player1_round4_active = 1                            
                else:
                    print("Round 3 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                    print("Now it will be round 4\n")
                    player1_round4_active = 1

#Round4
#`````` 
    while player1_round4_active == 1:#this checks if round4 is active
        choice = input("\nPlayer1, what do you want to do?\n[roll]\nEnter answer here:")
        if choice == ("roll"):
            print("Rolling dice...")
            dice1 = random.randint(1, 6)
            dice2 = random.randint(1, 6)
            if ((dice1 + dice2) % 2) == 0:
                player1_score = dice1 + dice2 + 10
                player1_round4_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer1, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player1_score = player1_score + dice3
                            loop = 0
                            print("Now it is Player2's turn to roll the dice\n")
                            player2_round4_active = 1                            
                else:
                    print("Now it is Player2's turn to roll the dice\n")
                    player2_round4_active = 1
            if ((dice1 + dice2) % 2) == 1:
                player1_score = dice1 + dice2 - 5
                player1_round4_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer1, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player1_score = player1_score + dice3
                            loop = 0
                            print("Now it is Player2's turn to roll the dice\n")
                            player2_round4_active = 1                            
                else:
                    print("Now it is Player2's turn to roll the dice\n")
                    player2_round4_active = 1
    while player2_round4_active == 1:#this checks if round4 is active
        choice = input("\nPlayer2, what do you want to do?\n[roll]\nEnter answer here:")
        if choice == ("roll"):
            print("Rolling dice...")
            dice1 = random.randint(1, 6)
            dice2 = random.randint(1, 6)
            if ((dice1 + dice2) % 2) == 0:
                player2_score = dice1 + dice2 + 10
                player2_round4_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer2, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player2_score = player2_score + dice3
                            loop = 0
                            print("Round 4 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                            print("Now it will be round 5\n")
                            player1_round4_active = 1                            
                else:
                    print("Round 4 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                    print("Now it will be round 5\n")
                    player1_round5_active = 1
            if ((dice1 + dice2) % 2) == 1:
                player2_score = dice1 + dice2 -5
                player2_round4_active = 0
                if dice1 == dice2:
                    loop = 1
                    while loop == 1:
                        choice = input("\nPlayer2, because you rolled a double you get an extra roll\n[roll]\nEnter answer here:")
                        if choice == ("roll"):
                            print("Rolling dice...")
                            dice3 = random.randint(1, 6)
                            player2_score = player2_score + dice3
                            loop = 0
                            print("Round 4 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                            print("Now it will be round 5\n")
                            player1_round5_active = 1                            
                else:
                    print("Round 4 has been done\nPlayer1's score is",player1_score,"\nPlayer2's score is",player2_score)
                    print("Now it will be round 5\n")
                    player1_round5_active = 1
