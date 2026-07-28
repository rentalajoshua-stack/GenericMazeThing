from Map import Map, TileType
import random
from collections import deque
from Entity import *

class Enemy(Entity):
    def __init__(self, icon, pos):
        super().__init__(icon, pos)

    def proximityCheck(self, player):
        if abs(self.pos[0] - player.pos[0]) <= 15 and abs(self.pos[1] - player.pos[1]) <= 15:
            if abs(self.pos[0] - player.pos[0]) <= 10 and abs(self.pos[1] - player.pos[1]) <= 10:
                return "chase"
            return "patrol"
        return ""
    
    def patrol(self, maze):
        directions = ["up", "down", "left", "right"]
        self.move(random.choice(directions), maze)
        if self.checkCollision(maze) is None:
            return True

    def chase(self, player, maze):
        start = self.pos
        goal = player.pos
        rows, cols = len(maze), len(maze[0])  # rows = y-count, cols = x-count

        if maze[start[1]][start[0]] == TileType.WALL or maze[goal[1]][goal[0]] == TileType.WALL:
            return None

        queue = deque([(start[0], start[1], [tuple(start)])])
        visited = {tuple(start)}

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        while queue:
            x, y, path = queue.popleft()

            if [x, y] == goal:
                if len(path) > 1:
                    self.pos = list(path[1])
                return path

            for dx, dy in directions:
                nx, ny = x + dx, y + dy

                if 0 <= nx < cols and 0 <= ny < rows:
                    if maze[ny][nx] != TileType.WALL and (nx, ny) not in visited:
                        visited.add((nx, ny))
                        new_path = path + [(nx, ny)]
                        queue.append((nx, ny, new_path))

        return None

    def attack(self, player):
        player.takeDamage(1) 
        pass

    def takeDamage(self, amount):
        self.health -= amount
        if self.health <= 0:
            self.die()

    def die(self):
        del self