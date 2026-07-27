from Map import Map, TileType
import random
from collections import deque

class inventoryItem:
    EMPTY = 0
    HEALTH_POTION = 1
    VISION_POTION = 2
    INVISIBILITY_POTION = 3
    SHEILD_POTION = 4
    KEY = 5
    TELEPORT_SCROLL = 6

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
    
class Player(Entity):
    def __init__(self, icon, pos, health=10, inventory=[0,0,0,0,0]):
        super().__init__(icon, pos)
        self.health = health
        self.inventory = inventory

    def inventoryFetch(self, item):
        return self.inventory[item]

    def inventoryAdd(self, item):
        text = "Inventory is full. Cannot add item."
        for i in range(len(self.inventory)):
            if self.inventory[i] == 0:
                self.inventory[i] = item
                itemVal = ""
                if item == inventoryItem.HEALTH_POTION:
                    itemVal = "Health Potion"
                elif item == inventoryItem.VISION_POTION:
                    itemVal = "Vision Potion"
                elif item == inventoryItem.INVISIBILITY_POTION:
                    itemVal = "Invisibility Potion"
                elif item == inventoryItem.SHEILD_POTION:
                    itemVal = "Shield Potion"
                elif item == inventoryItem.KEY:
                    itemVal = "Key"
                elif item == inventoryItem.TELEPORT_SCROLL:
                    itemVal = "Teleport Scroll"
                text = f"{itemVal} added to inventory."
                return True, text
        return False, text
    
    def inventoryRemove(self, item):
        self.inventory[item] = 0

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