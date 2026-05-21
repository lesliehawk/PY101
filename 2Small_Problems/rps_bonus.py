import random

VALID_CHOICES = ["rock", "paper", "scissors", "lizard", "Spock"]
ABBREV_CHOICES = ["r", "p", "sc", "l", "sp"]
WIN_SCORE = 5
VALID_USER_INPUT = ["no", "n", "yes", "y"]
WINNING_COMBOS = {
    "rock": ["scissors", "lizard"],
    "paper": ["rock", "Spock"],
    "scissors": ["paper", "lizard"],
    "lizard": ["paper", "Spock"],
    "Spock": ["scissors", "rock"],
}


def prompt(message):
    print(f"=> {message}")


def welcome(valid_answers):
    prompt(f"Welcome to {', '.join(valid_answers)}!")


def how_to_win(winning_score):
    prompt(f"First to {winning_score} points wins the match")


def retrieve_player_choice(abbrev_choices, choice_dict):
    while True:
        prompt("Choose by typing an abbreviation and press Enter:")
        print()

        for key, value in choice_dict.items():
            print(f"=> {key}:  {value}")

        player_choice = input().strip().lower()
        print(player_choice)

        if player_choice in abbrev_choices:
            return player_choice

        prompt("That's not a valid choice.")


def abbrev_to_word(choice_dict, abbreviation):
    return choice_dict[abbreviation]


def clear_screen():
    print("\033[2J\033[H", end="")

def win(winning_combos, first, second):
    return second in winning_combos[first]


def display_choices(player_choice, computer_choice):
    prompt(f"You chose: {player_choice}; Computer chose: {computer_choice}")


def display_results(winning_combos, player, computer):
    if win(winning_combos, player, computer):
        prompt("You won!")
    elif win(winning_combos, computer, player):
        prompt("Computer won!")
    else:
        prompt("It's a tie!")


def increment_score(score_dict, winning_combos, player, computer):
    if win(winning_combos, player, computer):
        score_dict["player"] += 1
    elif win(winning_combos, computer, player):
        score_dict["computer"] += 1


def display_scoreboard(player_points, computer_points):
    prompt(f"""*Scoreboard*
      Player: {player_points}   Computer: {computer_points}""")


def display_match_over(player_total, computer_total):
    if player_total == WIN_SCORE:
        prompt("Congratulations! You won the match!!!")
    elif computer_total == WIN_SCORE:
        prompt("Computer won the match! Better luck next time.")


def valid_user_input(input_list, user_input):
    return user_input in input_list


def play_again():
    while True:
        prompt("Do you want to play again?")
        answer = input().strip().lower()

        if not valid_user_input(VALID_USER_INPUT, answer):
            prompt("Invalid answer. Try again.")
        else:
            break

    return answer in ("yes", "y")


def match_ended(winning_score, player_points, computer_points):
    return winning_score in (player_points, computer_points)


def goodbye():
    prompt("Thanks for playing. Goodbye!")


def game():
    clear_screen()

    while True:
        choice_dict = dict(zip(ABBREV_CHOICES, VALID_CHOICES))
        scores = {"player": 0, "computer": 0}

        welcome(VALID_CHOICES)
        print()
        how_to_win(WIN_SCORE)
        print()

        while True:
            choice = retrieve_player_choice(ABBREV_CHOICES, choice_dict)

            clear_screen()

            choice = abbrev_to_word(choice_dict, choice)
            computer_choice = random.choice(VALID_CHOICES)

            display_choices(choice, computer_choice)
            display_results(WINNING_COMBOS, choice, computer_choice)
            increment_score(scores, WINNING_COMBOS, choice, computer_choice)
            display_scoreboard(scores["player"], scores["computer"])

            if match_ended(WIN_SCORE, scores["player"], scores["computer"]):
                break

        display_match_over(scores["player"], scores["computer"])

        if not play_again():
            break

        clear_screen()

    clear_screen()
    print()
    goodbye()
    print()

game()