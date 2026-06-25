import random


hands = ["rhb","lhb"]
roles = ["batsman", "bowler", "all-rounder"]
batting_styles = ["defensive", "balanced", "aggressive"]
bowling_styles = ["fast", "fast-medium", "medium-fast", "medium", "off-spin", "leg-spin"]
batting_strengths = ["fast", "fast-medium", "medium-fast", "medium", "off-spin", "leg-spin"]
bowling_strengths = ["defensive", "balanced", "aggressive"]

def main():
    your_team = create_team()
    enemy_team = computer_team(len(your_team))
    x = toss()
    if x == 'bat':
        first_innings = simulate_innings(your_team, enemy_team, 20, target=0, batting_second=False)
        print("Start of second innings. \n")
        second_innings = simulate_innings(enemy_team, your_team, 20, target=first_innings[0], batting_second=True)
    else:
        print("Start of first innings. \n")
        first_innings = simulate_innings(enemy_team, your_team, 20, target=0, batting_second=False)
        print("Start of second innings. \n")
        second_innings = simulate_innings(your_team, enemy_team, 20, target=first_innings[0], batting_second=True)






def create_player(name, hand, role, batting_style, bowling_style, batting_strength, bowling_strength):
    return {"name": name, "hand": hand, "role": role, "batting_style": batting_style, "bowling_style": bowling_style, "batting_strength": batting_strength, "bowling_strength": bowling_strength}

def create_random_player(name):
    return {"name": name, "hand": random.choice(hands), "role": random.choice(roles), "batting_style": random.choice(batting_styles), "bowling_style": random.choice(bowling_styles), "batting_strength": random.choice(batting_strengths),
            "bowling_strength": random.choice(bowling_strengths)}

def prompt_user(prompt, option_list):
    while True:
        question = input(prompt).strip().lower()
        if question in option_list:
            return question
        else:
            print("Not in list. Try again")

def small_team():
    while True:
        question = input("Do you want to play a game with less than 11 players? (y/n) ").strip().lower()
        if question == "y":
            while True:
                try:
                    number = int(input("How many players do you want per team (more than 1 less than 11)? "))
                    if number > 1 and number < 11:
                        return number
                    else:
                        print("Out of range.")
                        pass
                except ValueError:
                    print("Enter a number: ")
                    pass
        elif question == "n":
            return 11

def create_team():
    player_team = []
    for i in range(small_team()):
        name = input(f"Input name for player {i+1}: ")
        randomized = prompt_user("Do you want to randomize your team's attributes? (y/n) ", ["y","n"]).strip().lower()
        if randomized == "y":
            player_team.append(create_random_player(name))
        else:
            hand = prompt_user("Handedness (RHB, LHB): ", hands)
            role = prompt_user("Role (batsman, bowler, all-rounder): ", roles)
            batting_style = prompt_user("Enter a batting style (defensive, balanced, aggressive): ", batting_styles)
            bowling_style = prompt_user("Enter a bowling style (fast, fast-medium, medium-fast, medium, off-spin, leg-spin) : ", bowling_styles)
            batting_strength = prompt_user("Enter a batting strength (fast, fast-medium, medium-fast, medium, off-spin, leg-spin): ", batting_strengths)
            bowling_strength = prompt_user("Enter a bowling strength (defensive, balanced, aggressive): ", bowling_strengths)
            player_team.append(create_player(name, hand, role, batting_style, bowling_style, batting_strength, bowling_strength))
    return player_team

def computer_team(player_team_size):
    computer_team = []
    for i in range(player_team_size):
        computer_team.append(create_random_player(f"Player {i+1}"))
    return computer_team

def simulate_ball(batter, bowler):
    outcomes = [0,1,2,3,4,6,"W"]
    if batter["batting_style"] == "balanced":
        probabilities = [100,250,200,10,150,100,65]
    elif batter["batting_style"] == "aggressive":
        probabilities = [50,100,100,10,175,150,90]
    elif batter["batting_style"] == "defensive":
        probabilities = [100,300,290,10,125,50,50]
    if batter["batting_style"] == bowler["bowling_strength"]:
        probabilities[6] += 15
    if batter["batting_strength"] == bowler["bowling_style"]:
        probabilities[4] += 15
        probabilities [5] += 15
    if bowler["role"] == "batsman":
        probabilities[6] -= 40
    if batter["role"] == "bowler":
        for i in range(6):
            probabilities[i] -= 180
        probabilities[6] += 25
    if batter["role"] == "all-rounder":
        for i in range(6):
            probabilities[i] -= 10
        probabilities[6] += 5
    if bowler["role"] == "all-rounder":
        probabilities[6] -= 5
    for i in range(7):
        probabilities[i] = max(1,probabilities[i])
    result = random.choices(outcomes, weights=probabilities, k=1)[0]
    return result

def toss():
    coin_options = ["h","t"]
    while True:
        user_choice = input("Heads or Tails (h/t)? ").strip().lower()
        if user_choice in coin_options:
            coin = random.choice(coin_options)
            if user_choice == coin:
                while True:
                    innings_choice = input("You won the toss. Do you want to bat or bowl first? (bat/bowl) ").strip().lower()
                    if innings_choice in ["bat","bowl"]:
                        if innings_choice == "bat":
                            return "bat"
                        else:
                            return "bowl"
                    else:
                        print("Please enter a valid input.")
                        pass
            else:
                opponent_choice = random.choice(["bat","bowl"])
                print(f"You have lost the toss. The opponents have put you into {opponent_choice} first.")
                return opponent_choice
        else:
            print("Please enter a valid input.")
            pass

def batter_stat(batter):
    batter["runs"] = 0
    batter["balls"] = 0
    batter["4s"] = 0 #unused
    batter["6s"] = 0 #unused
    batter["out"] = False #unused

    return batter
"""
Unused function

def bowler_stat(bowler):
    bowler["overs"] = 0
    bowler["maidens"] = 0
    bowler["runs"] = 0
    bowler["wickets"] = 0
    bowler["consecutive"] = False

    return bowler
"""

def simulate_innings(batting_team, bowling_team, overs, target=0, batting_second=False):
    batting_order = [batter_stat(i) for i in batting_team]
    striker = batting_order[0]
    non_striker = batting_order[1]
    next_batter = 2
    total_runs = 0
    total_wickets = 0

    for over in range(overs):
        bowler = bowling_team[(len(bowling_team) - 1 - over) % len(bowling_team)]
        for ball in range(6):


            result = simulate_ball(striker,bowler)
            striker["balls"] += 1
            if result == "W":
                striker["out"] = True
                total_wickets += 1
                print(f'Out! {striker["name"]}: {striker["runs"]}({striker["balls"]})')
                if next_batter == len(batting_order):
                    if batting_second == True:
                        if total_runs == target:
                            print("It's a tie!.")
                            print(f"{total_runs}-{total_wickets}")
                            scoreboard(batting_team)
                            return (total_runs, total_wickets)
                        print(f"{total_runs}-{total_wickets}")
                        scoreboard(batting_team)
                        print("All out. The team batting first has won.")
                        print(f"{total_runs}-{total_wickets}")
                        return (total_runs, total_wickets)
                    else:
                        scoreboard(batting_team)
                        print(f"{total_runs}-{total_wickets}")
                        return (total_runs, total_wickets)
                striker = batting_order[next_batter]
                next_batter += 1
            else:
                striker["runs"] += result
                total_runs += result
                if batting_second == True:
                    if total_runs > target:
                        print("The team batting second has won.")
                        print(f"{total_runs}-{total_wickets}")
                        scoreboard(batting_team)
                        return (total_runs, total_wickets)

                # print(f"Striker {striker["name"]}: {striker["runs"]}({striker['balls']})*")
                # print(f"Nonstriker {non_striker["name"]}: {non_striker["runs"]}({non_striker['balls']})*")
                if result in [1,3]:
                    striker, non_striker = non_striker, striker
        print(f"{total_runs}-{total_wickets}, Overs: {over+1}")
        striker, non_striker = non_striker, striker

    if batting_second == True:
        if total_runs == target:
            print("It's a tie!.")
            print(f"{total_runs}-{total_wickets}")
            scoreboard(batting_team)
            return (total_runs, total_wickets)
        scoreboard(batting_team)
        print(f"{total_runs}-{total_wickets}")
        print("The team batting first has won.")
        return (total_runs, total_wickets)
    else:
        scoreboard(batting_team)
        print(f"{total_runs}-{total_wickets}")
        return (total_runs, total_wickets)

def scoreboard(batting_team):
    print("Name", "Runs", "Balls")
    for i in batting_team:
        print(i["name"], i["runs"], i["balls"])



if __name__ == "__main__":
    main()
