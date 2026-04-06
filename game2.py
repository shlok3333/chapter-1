import random

def game():
    print("you are playing a game")
    score = random.randint(0, 100)
    with open("score.txt")as f:
        high_score = f.read()
        if (high_score == ""):
            high_score=int(high_score)

        else:
            high_score=0


    print(f"your score is {score}")
    if(score > high_score):
        with open("score.txt", "w") as f:
            f.write(str(score))
        print("congratulations! you have the highest score")

    return score

game()