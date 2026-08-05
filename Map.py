import numpy as np
import random
import time
from collections import deque
from Chests import *

class TileType:
    WALL = 1
    FLOOR = 0
    TEXTURE = 2
    CHEST = 3
    DOOR = 4
    PLAYER = 5
    ENEMY = 6
    ROUTE = 7

class Map:
    def __init__(self, SIZE, rooms, visible, tiles=None, maze=None, chests=None):    #chests=[]
        self.SIZE = SIZE
        self.rooms = rooms
        self.visible = visible
        self.tiles = tiles
        self.maze = maze
        self.chests = chests if chests is not None else []                    #self.chests = chests                    # suffered from mutable default argument, changed to empty list in init
    
    def generateTiles(self):
        maze = np.full(self.SIZE, TileType.WALL)
        self.maze = maze
        return maze

    def randomRooms(self, numRooms):
        for i in range(numRooms):
            x,y = random.randint(5,self.SIZE[1]-6),random.randint(5,self.SIZE[0]-6)
            w,h = 5,5
            self.rooms.append((x,y,w,h))

    def route(self):
        start = (self.SIZE[1]-2,self.SIZE[0]-1)
        goal = (1,1)
        rows, cols = len(self.maze), len(self.maze[0])  # rows = y-count, cols = x-count

        if self.maze[start[1]][start[0]] == TileType.WALL or self.maze[goal[1]][goal[0]] == TileType.WALL:
            return None

        queue = deque([(start[0], start[1], [tuple(start)])])
        visited = {tuple(start)}

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        while queue:
            x, y, path = queue.popleft()

            if (x, y) == goal:
                if len(path) > 1:
                    self.pos = list(path[1])
                return path

            for dx, dy in directions:
                nx, ny = x + dx, y + dy

                if 0 <= nx < cols and 0 <= ny < rows:
                    if self.maze[ny][nx] != TileType.WALL and (nx, ny) not in visited:
                        visited.add((nx, ny))
                        new_path = path + [(nx, ny)]
                        queue.append((nx, ny, new_path))

        return None
    
    def generateMaze(self, route):
        print(self.maze)
        print()
        maze = self.generateTiles()
        print(maze)
        print()
        directions = [(-2, 0),(2, 0),(0, -2),(0, 2)]
        stack = [(1, 1)]
        maze[1][1] = TileType.FLOOR
        while stack:
            x, y = stack[-1]
            neighbors = []
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 1 <= nx < self.SIZE[0]-1 and 1 <= ny < self.SIZE[1]-1:
                    if nx % 2 == 1 and ny % 2 == 1:
                        if maze[nx][ny] == TileType.WALL:
                            neighbors.append((nx, ny, dx, dy))
            if neighbors:
                nx, ny, dx, dy = random.choice(neighbors)
                maze[x + dx//2][y + dy//2] = TileType.FLOOR
                maze[nx][ny] = TileType.FLOOR
                stack.append((nx, ny))
            else:
                stack.pop()

        print(maze)
        print()
        
        self.randomRooms(3)

        for room in self.rooms:
            x, y, w, h = room
            maze[y:y+h, x:x+w] = TileType.FLOOR
            chest_x = random.randint(x, x+w-1)
            chest_y = random.randint(y, y+h-1)
            maze[chest_y][chest_x] = TileType.CHEST
            self.chests.append(Chest([chest_x, chest_y]))

        for chest in self.chests:
            chest.assignItem()
        randChestKey = random.randint(0, len(self.chests)-1)
        self.chests[randChestKey].item = inventoryItem.KEY
    
        
        maze[self.SIZE[0]-1][self.SIZE[1]-2] = TileType.DOOR

        routeItem = self.route()
        if route:
            for item in routeItem:
                if maze[item[1]][item[0]] != TileType.CHEST:
                    maze[item[1]][item[0]] = TileType.ROUTE



        maze[self.SIZE[0]-1][self.SIZE[1]-2] = TileType.DOOR

        self.maze = maze

        return maze
    
maze = Map((25, 27), [(1, 1, 5, 5), (10, 10, 5, 5)], None)
maze.generateMaze(False)

print(maze.maze)
print(maze.chests)
for chest in maze.chests: print(chest.__dict__)