import random

class tile:
    def __init__(self):
        self.has_mine = False
        self.revealed = False
        self.surrounding_mines = 0
        self.coordinates = tuple()
        self.flagged = False
    

    def __repr__(self):
        if self.revealed == False:
            if self.flagged == True:
                return "(F)"
            return "( )"

        if self.has_mine == False:
            return f"({self.surrounding_mines})"
        else:
            return "(X)"


class minefield:
    def __init__(self, size, num_mines):
        self.size = size
        self.num_mines = num_mines
        self.mine_locations = []
        self.map = {}
        self.field = []

        self.generate_field()

    
    def __iter__(self):
        for row in range(self.size):
            for column in range(self.size):
                yield self.field[row][column]

    def generate_field(self):
        mine_locations = self.generate_mine_locations()
        for i in range(self.size):
            row = []
            for j in range(self.size):
                game_tile = tile()
                game_tile.coordinates = (j, i)
                self.map[game_tile.coordinates] = game_tile
                row.append(game_tile)
            self.field.append(row)

        self.place_mines(mine_locations)
        self.set_tile_surrounding_num()
    
    def generate_mine_locations(self):
        locations = []
        while len(locations) < self.num_mines:
            mine_location = (random.randint(0, self.size - 1), random.randint(0, self.size - 1))
            if mine_location in locations:
                continue
            locations.append(mine_location)
        return locations
    
    def place_mines(self, locations):
        for l in locations:
            tile = self.map[l]
            tile.has_mine = True
            print("planted mine")

    def set_tile_surrounding_num(self):
        for i in range(self.size):
            for j in range(self. size):
                coord_to_check = (i, j)
                tile = self.map[coord_to_check]
                surrounding_tiles = self.check_single_tile_surrounding(coord_to_check)
                count = 0
                for c in surrounding_tiles:
                    if self.map[c].has_mine == True:
                        count += 1
                tile.surrounding_mines = count
                
                    
    def check_single_tile_surrounding(self, coord):
        surrounding_tiles = []
        i = coord[0]
        j = coord[1]

        if self.is_valid_tile((i, j + 1)):
            surrounding_tiles.append((i, j + 1))
        if self.is_valid_tile((i + 1, j + 1)):
            surrounding_tiles.append((i + 1, j + 1))
        if self.is_valid_tile((i + 1, j)):
            surrounding_tiles.append((i + 1, j))
        if self.is_valid_tile((i + 1, j - 1)):
            surrounding_tiles.append((i + 1, j - 1))
        if self.is_valid_tile((i, j - 1)):
            surrounding_tiles.append((i, j - 1))
        if self.is_valid_tile((i - 1, j - 1)):
            surrounding_tiles.append((i - 1, j - 1))
        if self.is_valid_tile((i - 1, j)):
            surrounding_tiles.append((i - 1, j))
        if self.is_valid_tile((i - 1, j + 1)):
            surrounding_tiles.append((i - 1, j + 1))
        
        return surrounding_tiles

    def is_valid_tile(self, coord):
        return coord[0] >= 0 and coord[0] < self.size and coord[1] >= 0 and coord[1] < self.size
    
    def reveal_tile(self, coord):
        tile = self.map[coord]
        tile.revealed = True
        
        if tile.surrounding_mines == 0:
            surrounding_tiles = self.check_single_tile_surrounding(coord)
            for c in surrounding_tiles:
                if self.map[c].revealed != True:
                    self.reveal_tile(c)
        return

    def __repr__(self):
        res = ""
        for row in self.field:
            res += str(row) + "\n"
        return res






        
        

    