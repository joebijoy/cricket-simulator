from project import create_player, create_random_player, computer_team, simulate_ball, batter_stat

def test_create_player():
    player = create_player("Joe", "rhb", "batsman", "aggressive", "off-spin", "off-spin", "defensive")
    assert player["name"] == "Joe"
    assert player["hand"] == "rhb"
    assert player["role"] == "batsman"
    assert player["batting_style"] == "aggressive"
    assert player["bowling_style"] == "off-spin"
    assert player["batting_strength"] == "off-spin"
    assert player["bowling_strength"] == "defensive"

def test_create_random_player():
    player = create_random_player("Joe")
    assert player["name"] == "Joe"
    assert player["hand"] in ["rhb","lhb"]
    assert player["role"] in ["batsman", "bowler", "all-rounder"]
    assert player["batting_style"] in ["defensive", "balanced", "aggressive"]
    assert player["bowling_style"] in ["fast", "fast-medium", "medium-fast", "medium", "off-spin", "leg-spin"]
    assert player["batting_strength"] in ["fast", "fast-medium", "medium-fast", "medium", "off-spin", "leg-spin"]
    assert player["bowling_strength"] in ["defensive", "balanced", "aggressive"]

def test_computer_team():
    enemy_team = computer_team(5)
    assert len(enemy_team) == 5
    assert enemy_team[1]["name"] == "Player 2"
    assert enemy_team[3]["batting_style"] in ["defensive", "balanced", "aggressive"]

def test_simulate_ball():
    batter = create_random_player("Test 1")
    bowler = create_random_player("Test 2")
    ball = simulate_ball(batter, bowler)
    assert ball in [0,1,2,3,4,6,"W"]

def test_batter_stat():
    batter = create_random_player("Test 1")
    batter_stats = batter_stat(batter)
    assert batter_stats["runs"] == 0
    assert batter_stats["balls"] == 0
    assert batter_stats["4s"] == 0
    assert batter_stats["6s"] == 0
    assert batter["out"] == False
