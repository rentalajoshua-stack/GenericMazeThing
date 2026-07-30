from Map import Map, TileType
import random
from collections import deque
from Entity import *
from inventoryItems import inventoryItem

 
class Player(Entity):
    def __init__(self, icon, pos, health=10, inventory=[0,0,0,0,0], powerUp=None, inventoryIndex=0):
        super().__init__(icon, pos)
        self.health = health
        self.inventory = inventory
        self.powerUp = powerUp
        self.inventoryIndex = inventoryIndex

    def inventoryFetch(self, item):
        return self.inventory[item]

    def inventoryUse(self, item):
        pass

    def itemShiftLeft(self):
        if self.inventoryItem == 0:
            return
        else:
            self.inventoryIndex-=1

    def itemShiftLeft(self):
        if self.inventoryItem == 4:
            return
        else:
            self.inventoryIndex+=1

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

    def open(self, chest):
        self.inventoryAdd(chest.open())

