import random

def another_round():
    while True:
        player_choic = input('Bet again? answer y / n only').lower()
        if player_choic == 'y':
            return True
        elif player_choic == 'n':
            print('bye bye')
            return False


rate    = [   2,     3,    9,     7,   11]
symbols = ["🍒", "🍋", "⭐", "🔔", "💎"]
money = 50
print("=== SLOT MACHINE === \n")

dict = {}
for i in range(len(symbols)):
    dict[symbols[i]] = rate[i]

while True:
    bet = int(input('Place a bet:'))
    if bet > money:
        print("Your bet is greater than the money you have. Try again.")
        continue
    elif bet <= 0:
        print("Your bet must be greater than 0. Try again.")
        continue
    else:
        round = []
        for i in range(3):
            round += random.choice(symbols)
    print(round)
    if round[0] == round[1] == round[2]:
        money += bet * dict[round[0]] * 777
        print(f'You scored big! you won {bet * dict[round[0]] * 777} $ \nyou have {money}$ in total')
        if not another_round():
            break
        continue
    elif round[0] == round[1] or round[1] == round[2] or round[0] == round[2]:
        for i in range(2):
            if round.count(round[i]) == 2:
                money += bet * dict[round[i]]
                print(f'You won {bet * dict[round[i]]} $ \nyou have {money}$ in total')
                break
        if not another_round():
            break
        continue
    else:
        money -= bet
        print(f'You lost the round. you have {money}$ in total')
        if not another_round():
            break
        continue
