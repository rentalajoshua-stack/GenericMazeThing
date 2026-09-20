import json
import os
from Player import Player
from Enemies import Enemy
from Chests import Chest
from Map import Map, TileType
import numpy as np

def playerToDict(player):
    return {
        "name": "Player",
        "pos": player.pos,
        "health": player.health,
        "inventory": player.inventory,
        "powerUp": player.powerUp,
        "inventoryIndex": player.inventoryIndex
    }

def enemyToDict(enemy):
    return {
        "name": "Enemy",
        "pos": enemy.pos
    }

def mapToDict(map):
    return {
        "name": "Map",
        "SIZE": map.SIZE,
        "rooms": map.rooms,
        "visible": map.visible,
        "tiles": map.tiles.tolist() if map.tiles is not None else None,
        "maze": map.maze.tolist(),
        "chests": [chestToDict(chest) for chest in map.chests]
    }

def chestToDict(chest):
    return {
        "name": "chest",
        "pos": chest.pos,
        "item": chest.item, 
        "opened": chest.opened
        }

def toClass(dict, icon=None):
    print(dict)
    print("too class")
    try:
        class_name = dict.get("name")
        if class_name == "Player":
            print("player")
            return Player(icon, dict["pos"], dict["health"], dict["inventory"], dict["powerUp"], dict["inventoryIndex"])
        elif class_name == "Enemy":
            print("enemy")
            return Enemy(icon, dict["pos"])
        elif class_name == "chest":
            print("chest")
            return Chest(dict["pos"], dict["opened"], dict["item"])
        elif class_name == "Map":
            print("map")
            return Map(dict["SIZE"], dict["rooms"], dict["visible"], np.array(dict["tiles"]) if dict["tiles"] is not None else None, np.array(dict["maze"]), [toClass(chest) for chest in dict["chests"]])
        else:
            print("else")
    except Exception as e:
        print("toClass failed for", dict, "->", e)
        return None
    
def newFile():
    with open("save.json", "w") as f:
        json.dump({"map": [], "player": [], "enemies": []}, f)

def assignToFile(map, player, enemies):
    with open("save.json", "r") as f:
        data = json.load(f)
    data["map"] = map
    data["player"] = player
    data["enemies"] = enemies
    with open("save.json", "w") as f:
        json.dump(data, f)

def loadFromFile():
    with open("save.json", "r") as f:
        data = json.load(f)
    return data["map"], data["player"], data["enemies"]

def createFromFile():
    map, player, enemies = loadFromFile()
    return map, player, enemies

def clearFile():
    with open("save.json", "w") as f:
        json.dump({"map": [], "player": [], "enemies": []}, f)

#print("file", loadFromFile())