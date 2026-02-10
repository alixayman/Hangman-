from words import *
import random
hangman_art = {0: ("   ",
                  "   ",
                  "   "),
              1: (" o ",
                  "   ",
                  "   "),
              2: (" o ",
                  " | ",
                  "   "),
              3: (" o ",
                  "/| ",
                  "   "),
              4: (" o ",
                  "/|\\ ",
                  "   "),
              5: (" o ",
                  "/|\\",
                  "/  "),
              6: (" o ",
                  "/|\\",
                  "/ \\")}
def choose_difficulty():
    while True:
        print("Choose your difficulty: ")
        print("[1] Easy")
        print("[2] Medium")
        print("[3] Hard")
        difficulty = input("Enter a number: ")
        if difficulty=="1":
            return "Easy"
        elif difficulty=="2":
            return "Medium"
        elif difficulty=="3":
            return "Hard"
        else:
            print("Invalid input!")
    
def choose_category(difficulty):
    categories = {
        "Easy": {
            "1": ("Animals", animals_easy),
            "2": ("Food", food_easy),
            "3": ("Nature", nature_easy),
            "4": ("Objects", objects_easy)
        },
        "Medium": {
            "1": ("Animals", animals_medium),
            "2": ("Food", food_medium),
            "3": ("Places", places_medium),
            "4": ("Technology", technology_medium),
            "5": ("People", people_medium)
        },
        "Hard": {
            "1": ("Animals", animals_hard),
            "2": ("Food", food_hard),
            "3": ("Nature", nature_hard),
            "4": ("Technology", technology_hard),
            "5": ("Society", society_hard)
        }
    }
    while True:
        print("Choose your Category: ")
        for num, (name, _) in categories[difficulty].items():
            print(f"[{num}] {name}")
        choice = input("Enter a number: ")
        if choice in categories[difficulty]:
            category_name, word_list = categories[difficulty][choice]
            return word_list.copy(), category_name
        else:
            print("Invalid input!")

def display_hangman(wrong_guesses):
    print("*********")
    for line in hangman_art[wrong_guesses]:
        print(line)
    print("*********")
    
def display_hint(hint):
    print(" ".join(hint))
    print()

def reveal_letter(answer,hint,guesses):
    while True:
        char = random.choice(answer)
        if char not in hint:
            for i in range(len(answer)):
                if answer[i] == char:
                    hint[i] = char
                    guesses.add(char)
            break
def generate_word(used_set,used_words):
    if len(used_set)==len(used_words):
        return None
    while True:
        answer = random.choice(used_words)
        if answer not in used_set:
            used_set.add(answer)
            return answer
def main():
    wins = 0
    losses = 0
    used_answers = {("Easy","Animals"):set(),("Easy","Food"):set(),("Easy","Nature"):set(),
                   ("Easy","Objects"):set(),("Medium","Animals"):set(),("Medium","Food"):set(),
                   ("Medium","Places"):set(),("Medium","Technology"):set(),("Medium","People"):set(),
                   ("Hard","Animals"):set(),("Hard","Food"):set(),("Hard","Nature"):set(),
                   ("Hard","Technology"):set(),("Hard","Society"):set()}
    while True:
        difficulty = choose_difficulty()
        used_words,category = choose_category(difficulty)
        answer = generate_word(used_answers[(difficulty,category)],used_words)
        if answer is None:
            print("You have completed all words in this category,please choose another one")
            continue
        guesses = set()
        hint  = ["_"]*len(answer)
        hint_used = False
        wrong_guesses = 0
        while True:
            display_hangman(wrong_guesses)
            print(f"Category: {category} | Difficulty: {difficulty}")
            display_hint(hint)
            print(f"Remaining attempts: {6 - wrong_guesses}")
            guess = input("Enter your guess or press # for a hint: ").lower()
            if guess in guesses:
                print(f"{guess} is already a guess")
                continue
            if guess == "#" and not hint_used:
                reveal_letter(answer,hint,guesses)
                print("The hint: ")
                display_hint(hint)
                hint_used = True
                continue
            if guess == "#" and hint_used:
                print("You have already used your hint")
                continue
            if len(guess)!=1 or not guess.isalpha():
                print(f"{guess} is not a valid input")
                continue
            guesses.add(guess)
            if guess in answer:
                for i in range(len(answer)):
                    if answer[i] == guess:
                        hint[i] = guess
            else:
                wrong_guesses +=1
            if "_" not in hint:
                print(f"You Won! The answer was {answer}")
                wins += 1
                break
            if wrong_guesses >= 6:
                print(f"You Lost! The answer was {answer}")
                losses+=1
                break
        while True:
            print("Do you want to play again?")
            print("[1] Yes")
            print("[2] No")
            play_again = input("Enter a number: ")
            if play_again == "1" or play_again == "2":
                break
            else:
                print("Invalid input!")
        if play_again == "2":
            print("********************************")
            print(f"Total played: {wins+losses} | Wins: {wins} | Losses: {losses}")
            print("********************************")
            break

    print("THE END")

if __name__=="__main__":
    main()