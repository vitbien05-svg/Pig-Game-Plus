import random


def rolling():
    roll = random.randint(1, 6)
    return roll


def penaltyForX2(score):
    if score >= 10:
        return int(round(score * 0.85, 0))
    else:
        return max(0, score)


maxScore = 100
numPlayers = 0
while True:
    num = input("Press the number players you want to play(2-4): ")
    if num.isdigit():
        if 2 <= int(num) <= 4:
            numPlayers = int(num)
            break
        else:
            print("something wrong, input again 😐😐😐")
    else:
        print("something wrong, input again 😐😐😐")

lstNumPlayers = [0 for i in range(numPlayers)]

while max(lstNumPlayers) < maxScore:
    for player in range(len(lstNumPlayers)):
        print("====================")
        print(f"Turn of player {player + 1}:", int(lstNumPlayers[player]))
        roundScore = 0
        while True:
            decision = input(
                "roll a dice(press Y) or stop(impress x) $x2 property or /2(press L)$: "
            )
            if decision.strip().lower() == "y":
                diceValue = rolling()
                if diceValue == 1:
                    roundScore = 0
                    print("congratulation 🐧🐧🐧")
                    break
                roundScore += diceValue
                print(f"you rolled:{diceValue} | round total = {roundScore}")
            elif decision.strip().lower() == "l":
                diceValue = rolling()
                if diceValue % 2 != 0:
                    if roundScore == 0:
                        print("A miss is as good as a mile 🫡🫡🫡")
                        break
                    elif roundScore != 0:
                        roundScore = 0
                        if lstNumPlayers[player] >= 10:
                            lstNumPlayers[player] = penaltyForX2(lstNumPlayers[player])
                        print(" Let bygones be bygones. 😏😏😏")
                        break
                else:
                    if roundScore == 0:
                        roundScore = diceValue * 2
                    else:
                        roundScore *= 2
                    print("dice before x2:", diceValue)
                    print("dice a roll after x2:", roundScore)
            elif decision.strip().lower() == "x":
                break
            else:
                print("pls just only press Y, X, L")
        lstNumPlayers[player] += roundScore
        print(f"total of player {player + 1}:", int(lstNumPlayers[player]))
        print()
        if max(lstNumPlayers) >= maxScore:
            break

print(
    f"congratulation the player {lstNumPlayers.index(max(lstNumPlayers)) + 1} with scores: {max(lstNumPlayers)} 💪"
)
print("🎉🎉🎉🎉🎉")
