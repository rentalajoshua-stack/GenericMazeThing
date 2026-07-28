from Map import Map, TileType
import random
from collections import deque

class Entity:
    def __init__(self, icon, pos):
        self.icon = icon
        self.pos = pos

    def checkCollision(self, maze):
        try:
            x, y = self.pos
            if maze[y][x] == TileType.WALL:
                return True
            if y>= len(maze) or y < 0 or x >= len(maze[0]) or x < 0:
                return True
            return False
        except IndexError:
            return None

    def move(self, direction, maze):
        check = self.checkCollision(maze)
        if check is None:
            return True
        if direction == "up":
            self.pos[1] -= 1
            if self.checkCollision(maze):
                self.pos[1] += 1
        elif direction == "down":
            self.pos[1] += 1
            if self.checkCollision(maze):
                self.pos[1] -= 1
        elif direction == "left":
            self.pos[0] -= 1
            if self.checkCollision(maze):
                self.pos[0] += 1
        elif direction == "right":
            self.pos[0] += 1
            if self.checkCollision(maze):
                self.pos[0] -= 1
        return False

    def takeDamage(self, amount):
        self.health -= amount
        if self.health <= 0:
            return True
        return False
 