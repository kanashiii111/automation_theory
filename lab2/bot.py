ROCK = 1
PAPER = 2
SCISSORS = 3
history = []
patterns = {}
my_prev_choice = PAPER

def set_parameters(set_count: int, wins_per_set: int) -> None: ...
def on_game_start() -> None: ...

def counter(choice: int) -> int:
    if choice == ROCK: return PAPER
    if choice == PAPER: return SCISSORS
    return ROCK

def predict(previous_opponent_choice: int) -> int:
    global history, patterns
    history.append(previous_opponent_choice)
    if len(history) >= 3:
        pattern = (history[-3], history[-2])
        current = history[-1]
        if pattern not in patterns:
            patterns[pattern] = {ROCK: 0, PAPER: 0, SCISSORS: 0}
        patterns[pattern][current] += 1
        current_pattern = (history[-2], history[-1])
        if current_pattern in patterns:
            return max(patterns[current_pattern], key=patterns[current_pattern].get)
        else:
            return previous_opponent_choice
    else:
        return previous_opponent_choice

def choose(previous_opponent_choice: int) -> int:
    global my_prev_choice
    if previous_opponent_choice == 0:
        my_prev_choice = PAPER
        return PAPER
    predicted_opponent_move = predict(previous_opponent_choice)
    my_prev_choice = counter(predicted_opponent_move)
    return my_prev_choice