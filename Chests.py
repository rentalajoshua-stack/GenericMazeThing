import pygame as pg
from inventoryItems import inventoryItem
import random


class Chest:
    def __init__(self, pos, opened=False, item=inventoryItem.KEY):
        self.pos = pos
        self.item = item
        self.opened = opened

    def assignItem(self):
        self.item = random.randint(1,5)

    def open(self):
        if not self.opened:
            self.opened = True
            return self.item
        return 0     

