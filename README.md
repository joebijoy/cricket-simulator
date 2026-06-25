# CRICKET SIMULATOR
#### Video Demo: [URL](https://www.youtube.com/watch?v=eExSTQDx8yU)
#### Description:
This is a very basic cricket simulator that can be expanded on. The first function is create_player(args) which is used for the user to be able to create a player using a name and six attributes. The attributes currently have little functionality; however, a few attributes, including role, batting_style, and batting/bowling_strength are used later on.

The second function is create_random_player(args) which is the backbone that allows the computer team to get generated. It randomizes all the player attributes and assigns name as Player x, where x is the order of the player on the team. This function is also called when the user wants to randomize the attributes of players on their team.

The next function is prompt_user(args), a simple prompting function. This allows for me to call for prompts in create_player(args) without having to require user input in the create_player(args) function itself.

The next function is called small_team(). This function calls for a user input and allows for the user to simulate a cricket match with a small sized team greater than 2 (required to have two batsman on field at a time), but less than 11.

Then comes the create_team() function. This leverages the previous listed functions including small_team(), prompt_user(args), create_player(args), and create_random_player(args). It outputs a team of a size that the player dictates.

Next is the computer_team(args) function, which creates a random team that the user will play against. The size of the team will be matched to the size of the user team in the main function.

The next function is for the game "engine", which is the simulate_ball(args) function. It takes in a batter and bowler and simulates the bowler bowling to the batsman. Using the random module, I used weighted probabilities to decide how each ball would play out. If a true bowler is bowling to a true batsman, the probabilities depend on three things: the batting_style of the batsman, the batting_strength of the batsman, and the bowling_strength of the bowler. Aggressive batsmen are more likely to get out but are also more likely to hit fours and sixes while defensive batsmen tend to score less and also get out less. A balanced batsman is somewhere in the middle. If the batting_strength of the batsman is equivalent to the bowling_style of the bowler, the batsman gets a small boost to their boundary hitting. If the bowling_strength of the bowler matches the batting_style of the batsman, the bowler gets a small boost to their wicket taking ability. If the batsman isn't traditionally a batsman, they are much less likely to score and much more likely to get out. If the bowler is traditionally a batsman, the bowler is much less likely to get the batsman out. All-rounders get a slight nerf in their wicket taking ability and run-getting ability.

The toss() function allows for the user to pick whether they want to bat or bowl first if they win the toss. Otherwise, the computer randomly picks whether to bat or bowl.

The batter_stat(args) function initializes more key-value pairs to the player dictionary in order to append to them when the innings is getting played. I also created a bowler_stat(args) function but it is unused as I realized I overscoped for this project.

The key function for this project is simulate_innings(args), which initializes a few variables. First, it creates a batting order with all the batsman that exist on the team. A striker and non-striker are also established. Two batsman need to be on the field at one time. The next_batter variable exists as an index to choose the next batsman in the list once a current batter gets out. Then total_runs and total_wickets get initialized to track the runs and wickets in the innings. In the simulate_innings(args) function, there exists an "overs" arg that is hardcoded to 20 for this version. If the team is batting second (also a keyword), the simulate_innings function also takes in a target. This function then simulates the number of overs specified (20 in this version). One over is six balls, so the simulate_ball function gets run six times. At the end of every over, the score is printed. If a batsman ends up getting out, the next batsman in line comes to the crease until all batsman are out. At the end of every over, or when the batsman get 1 or 3 runs, the striker and non_striker switch places. If the innings is simulated for a team batting second, the result is displayed once the innings is over, either when the team batting second is all out, or when the team batting second fails to reach the target, or when the team batting second passes the target.

There is also a scoreboard(args) function defined after the simulate_innings(args) function, which is used in the simulate_innings(args) function. The purpose is to generate a final scoreboard that shows the runs and wickets of each batsman of each team as their innings ends.

In main, the user is allowed to create a team, and then the computer creates a randomized team for the opponent. The first innings is run, and then the second innings is run.
