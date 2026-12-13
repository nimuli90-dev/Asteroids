import os


def check_highscore(score):
    if os.path.exists("highscore.txt"):
        with open("highscore.txt", "r") as f:
            highscore = int(f.read())
            if score > highscore:
                with open("highscore.txt", "w") as f:
                    f.write(str(score))
                    print(f"Congratulations for beating your record! Your new highscore is {score}.")
            elif highscore == score: print("Wow! You tied with your highscore, want to try again?")
            else: print(f"Ah man you're off by {highscore - score} points from setting a new record. Want to try again?")

    else:
        with open("highscore.txt", "w") as f:
            f.write(str(score))
            print(f"Wow! your new highscore is {score}.")