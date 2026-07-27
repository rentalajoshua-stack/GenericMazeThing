from Map import *

class Map():
    def __init__(self, SIZE, rooms, visible, tiles=None, maze=None):
        self.SIZE = SIZE
        self.rooms = rooms
        self.visible = visible
        self.tiles = tiles
        self.maze = maze

    def generateTiles(self):
        tiles = np.full(self.SIZE, TileType.WALL.value)
        self.tiles =tiles
        return tiles
        #print(tiles.to_string(index=False, header=False))
    
    def printMap(self, position, icon, vision, torches, enemies):
        maze = self.maze.copy()
        prntmap = []
        visible = self.visible.copy()
        visible = np.full(SIZE, False)
        vision = vision.value
        
        px, py = position
        maze[py][px] = TileType.PLAYER.value

        if vision == VisionType.BIGMAP.value:
            
            view_height = 25
            view_width = 25

            half_h = view_height // 2
            half_w = view_width // 2

            top = px - half_h
            left = py - half_w

            if top < 0:
                top = 0
            if left < 0:
                left = 0

            if top + view_height > self.SIZE[0]:
                top = self.SIZE[0] - view_height
            if left + view_width > self.SIZE[1]:
                left = self.SIZE[1] - view_width

            for enemy in enemies:
                maze[enemy.position[0]][enemy.position[1]] = enemy.icon

            maze[position[0]][position[1]] = icon

                    
            for y in range(top, top + view_height):
                row = []
                for x in range(left, left + view_width):
                    tile = maze[y][x]

                    if tile in (TileType.FLOOR.value, TileType.TEXTURE.value):
                        continue
                    if tile == TileType.CHEST.value:
                        maze[y][x] = f"{YELLOW}[?]{RESET}"
                    if tile == TileType.DOOR.value:
                        maze[y][x] = f"{GREEN}(+){RESET}" 
                    if tile == TileType.TORCH.value:
                        maze[y][x] = f"{ORANGE} i {RESET}" 
                    if tile in TileType.ENEMYS.value:
                        time.sleep(2)
                        print("works here")
                        maze[y][x] = f" {RED + tile + RESET} " 

                    row.append(maze[y][x])
                prntmap.append(row)
                    

            for row in prntmap:
                print(" ".join(padCell(cell) for cell in row))
                print("\r", end="")

        if vision == VisionType.FULL.value:

            for enemy in enemies:
                maze[enemy.position[0]][enemy.position[1]] = enemy.icon
            
            for y in range(self.SIZE[0]):
                row_output = []

                for x in range(self.SIZE[1]):

                    cell = maze[y][x]

                    if cell == TileType.PLAYER.value:
                        cell = icon

                    elif cell == TileType.CHEST.value:
                        cell = f"{YELLOW}[?]{RESET}"

                    elif cell == TileType.OPENED_CHEST.value:
                        cell = f"{YELLOW}[ ]{RESET}"

                    elif cell == TileType.DOOR.value:
                        cell = f"{GREEN}(+){RESET}"

                    elif cell in TileType.ENEMYS.value:
                        cell = f"{RED}{cell}{RESET}"

                    row_output.append(padCell(cell))

                print("\r" + " ".join(row_output))

            
        elif vision == VisionType.FOV.value:
            for i in range(self.SIZE[0]):
                for j in range(self.SIZE[1]):
                    if abs(position[0]-i) < 4 and abs(position[1]-j) < 4:
                        visible[j][i] = True
            endx = SIZE[0]-1
            endy = SIZE[1]-2

            for i in range(self.SIZE[1]):
                for j in range(self.SIZE[0]):
                    if abs(endx-i) < 4 and abs(endy-j) < 4:
                        visible[i][j] = True

            for k in range(len(torches)):
                for i in range(self.SIZE[1]):
                    for j in range(self.SIZE[0]):
                        if abs(torches[k][1] - i) < 4 and abs(torches[k][0]-j) < 4:
                                visible[i][j] = True
            
            for enemy in enemies:
                for i in range(self.SIZE[0]):
                    for j in range(self.SIZE[1]):
                        if abs(enemy.position[0]-i) < 2 and abs(enemy.position[1]-j) < 2:
                            visible[j][i] = True
                
            maze[position[0]][position[1]] = icon
            visible[position[0]][position[1]] = True
            for y in range(self.SIZE[0]):
                line = []
                for x in range(self.SIZE[1]):
                    if visible[y][x]:
                        tile = maze[y][x]  # read only, never write back
                        if tile == TileType.CHEST.value:
                            tile = f"{YELLOW}[?]{RESET}"
                        elif tile == TileType.OPENED_CHEST.value:
                            tile = f"{YELLOW}[ ]{RESET}"
                        elif tile == TileType.DOOR.value:
                            tile = f"{GREEN}(+){RESET}"
                        elif tile == TileType.TORCH.value:
                            tile = f"{ORANGE} i {RESET}"
                        elif tile in TileType.ENEMYS.value:
                            tile = f"{RED}{tile}{RESET}"
                        line.append(padCell(tile))
                    else:
                        line.append("   ")
                print(" ".join(line))
                print("\r", end="")
                        



    def generateMaze(self):
        self.maze = self.generateTiles()
        directions = [(-2, 0),(2, 0),(0, -2),(0, 2)]
        stack = [(1, 1)]
        self.maze[1][1] = TileType.FLOOR.value
        while stack:
            x, y = stack[-1]
            neighbors = []
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 1 <= nx < self.SIZE[0]-1 and 1 <= ny < self.SIZE[1]-1:
                    if nx % 2 == 1 and ny % 2 == 1:
                        if self.maze[nx][ny] == TileType.WALL.value:
                            neighbors.append((nx, ny, dx, dy))
            if neighbors:
                nx, ny, dx, dy = random.choice(neighbors)
                self.maze[x + dx//2][y + dy//2] = TileType.FLOOR.value
                self.maze[nx][ny] = TileType.FLOOR.value
                stack.append((nx, ny))
            else:
                stack.pop()
        self.maze[self.SIZE[0]-1][self.SIZE[1]-2] = TileType.DOOR.value
        return self.maze

    def generateRooms(self, maze):

        for i in range(self.rooms):
            yCornerCoords = random.randint(1,self.SIZE[0]-7)
            xCornerCoords = random.randint(1,self.SIZE[1]-7)
            height = random.randint(2,5)
            width = random.randint(2,5)
            self.maze[yCornerCoords:yCornerCoords+height, xCornerCoords:xCornerCoords+width] = TileType.TEXTURE.value 
            chestCoord = [random.randint(yCornerCoords,yCornerCoords+height), random.randint(xCornerCoords,xCornerCoords+width)]
            print(chestCoord)
            while self.maze[chestCoord[0]][chestCoord[1]] == TileType.CHEST.value:
                chestCoord = [random.randint(yCornerCoords,yCornerCoords+height), random.randint(xCornerCoords,xCornerCoords+width)]
            self.maze[chestCoord[0]][chestCoord[1]] = TileType.CHEST.value

        return maze

    #def generatePath(self, maze):
        path = pathfind((1,1), (SIZE[0]-2, SIZE[1]-2))
        for item in path:
            x, y = item
            self.maze[x][y] = TileType.ROUTE.value
        
        return maze
