from classes import tile, minefield


def main():
    game_size = int(input(
        "Game size:"
    ))
    num_mines = int(input(
        "Number of mines:"
    ))
    game_field = minefield(game_size, num_mines)
    print(game_field)

    while True:
        choice_i = int(input(
            "From which row would you like to choose:"
        ))
        if choice_i < 1 or choice_i > game_field.size:
            print("invalid choice")
            continue

        choice_j = int(input(
            "From which column would you like to choose:"
        ))
        if choice_j < 1 or choice_j > game_field.size:
            print("invalid choice")
            continue

        choice = (choice_i - 1, choice_j - 1)
        chosen_tile = game_field.map[choice]

        action = input(
            "[R]eveal the tile or [F]lag it as a mine?:"
        )

        if action.lower() == "r":
            game_field.reveal_tile(choice)
            print(game_field)

            if chosen_tile.has_mine == True:
                print("boom, game over :(")
                reveal_all(game_field)
                break
                
        if action.lower() == "f":
            if chosen_tile.flagged == False:
                chosen_tile.flagged = True
            else:
                chosen_tile.flagged = False
            print(game_field)
        
        if check_win(game_field):
            print("You win!")
            reveal_all(game_field)
            break
        
    
    print("thank you for playing")
    return

def check_win(field):
    for t in field:
        if t.flagged != t.has_mine:
            return False
    return True

def reveal_all(field):
    for t in field:
        field.reveal_tile(t.coordinates)
    print(field)

if __name__ == "__main__":
    main()






