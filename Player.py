from Map import Map, TileType
import random
from collections import deque
from Entity import *
from inventoryItems import inventoryItem, itemNames

inventoryItemNames = {
    v: k
    for k, v in vars(inventoryItem).items()
    if not k.startswith("__")
}
 
class Player(Entity):
    def __init__(self, icon, pos, health=10, inventory=[0,0,0,0,0], inventoryIndex=0, vision=False, visibility=True, sheild=5):
        super().__init__(icon, pos)
        self.health = health
        self.inventory = inventory
        self.inventoryIndex = inventoryIndex
        self.vision = vision
        self.visibility = visibility
        self.sheild = sheild

    def takeDamage(self, amount):
        if self.sheild > 0:
            return super().takeDamage(amount)
        self.sheild -= 1

    def inventoryFetch(self, item):
        item = self.inventory[item]
        return inventoryItemNames[item].lower().replace("_", " ") if item != 0 else "empty"

    def inventoryUse(self, maze):
        index = self.inventoryIndex
        item = self.inventory[index]
        if item < 1:
            return
        self.vision = False
        self.visibility = True
        self.sheild = 0
        match item:
            case 1:
                print(1)
                boost = random.randint(1,4)
                self.addHealth(boost)
            case 2:
                print(2)
                self.vision = True
            case 3:
                print(3)
                self.visibility = False
            case 4:
                print(4)
                self.sheild += 5
            case 5:
                print(5)
                print("done")
                x, y = random.randint(0,25), random.randint(0,25)
                self.pos = x,y
                while not self.checkCollision(maze):
                    x, y = random.randint(0,25), random.randint(0,25)
                    self.pos = x,y
            case _:
                print("?")
                return
        self.inventory[index] = 0
        print("index cleared")

    def itemShiftLeft(self):
        if self.inventoryIndex == 0:
            return
        else:
            self.inventoryIndex-=1

    def itemShiftRight(self):
        if self.inventoryIndex == 4:
            return
        else:
            self.inventoryIndex+=1

    def inventoryAdd(self, item):
        text = "Inventory is full. Cannot add item."
        for i in range(len(self.inventory)):
            self.inventoryIndex = i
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

    def open(self, chest):
        self.inventoryAdd(chest.open())

    def addHealth(self, healing, max=10):
        new = self.health + healing
        if new > max:
            self.health = max
        else:
            self.health = new


