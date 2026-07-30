from Map import Map, TileType
from Player import *
import pygame as pg
import time
from Player import Player
from Enemies import Enemy



pg.init()
font = pg.font.Font('freesansbold.ttf', 32)

maze = Map((25, 37), [(1, 1, 5, 5), (32,20,4,4)], None)
maze.generateMaze(True)

# window creation
screen = pg.display.set_mode((640*1.5,640))
clock = pg.time.Clock()

deltaTime = 0.1 # multiply time dependant maths with this 
w, h = screen.get_size()

wallImg = pg.image.load(r"C:\Users\vijay\OneDrive - King Edward VI Grammar School\Dungeon-Crawler\floor.png").convert_alpha()
wallImg = pg.transform.scale(wallImg, (w//37, h//25))
floorImg = pg.image.load(r"C:\Users\vijay\OneDrive - King Edward VI Grammar School\Dungeon-Crawler\altWall.png").convert_alpha()
floorImg = pg.transform.scale(floorImg, (w//37, h//25))
doorImg = pg.image.load(r"C:\Users\vijay\OneDrive - King Edward VI Grammar School\Dungeon-Crawler\door.png").convert_alpha()
doorImg = pg.transform.scale(doorImg, (w//37, h//25))
playerImg = pg.image.load(r"C:\Users\vijay\OneDrive - King Edward VI Grammar School\Dungeon-Crawler\pLeft.png").convert_alpha()
playerImg = pg.transform.scale(playerImg, (w//37, h//25))
healthBarYImg = pg.image.load(r"C:\Users\vijay\OneDrive - King Edward VI Grammar School\Dungeon-Crawler\healthY.png").convert_alpha()
healthBarYImg = pg.transform.scale(healthBarYImg, (w//(37*4), h//(37)))
enemiesImg = pg.image.load(r"C:\Users\vijay\OneDrive - King Edward VI Grammar School\Dungeon-Crawler\enemy.png").convert_alpha()
enemiesImg = pg.transform.scale(enemiesImg, (w//(37), h//(25)))
routeImg = pg.image.load(r"C:\Users\vijay\OneDrive - King Edward VI Grammar School\Dungeon-Crawler\wall.png").convert_alpha()
routeImg = pg.transform.scale(routeImg, (w//(37), h//(25)))
openImg = pg.image.load(r"C:\Users\vijay\OneDrive - King Edward VI Grammar School\Dungeon-Crawler\chest.png").convert_alpha()
openImg = pg.transform.scale(openImg, (w//37, h//25))
closedImg = pg.image.load(r"C:\Users\vijay\OneDrive - King Edward VI Grammar School\Dungeon-Crawler\closedChest.png").convert_alpha()
closedImg = pg.transform.scale(closedImg, (w//37, h//25))
emptyItem = pg.image.load(r"C:\Users\vijay\OneDrive - King Edward VI Grammar School\Dungeon-Crawler\EmptyItem.png").convert_alpha()
emptyItem = pg.transform.scale(emptyItem, (w//37, h//25))

player1 = Player(playerImg, [1, 1])

def displayReveal(points):
    overlay = pg.Surface((w, h), pg.SRCALPHA)  # Create a transparent surface
    overlay.fill((0, 0, 0, 241))  # Fill it with a semi-transparent black color to create a
      # base darkness across the whole screen

    tileW, tileH = w // 37, h // 25
    
    layersUse = [
        (100, 210),
        (85, 180),
        (70, 160),
        (40, 60),
        (35, 0),
    ]

    rect = []
    for point in points:
        try: 
            points[2] 
        except IndexError:
            layers = layersUse
        else:
            layers = layersUse[:-2]
        pos = point
        centerX = pos[0] * tileW + tileW // 2
        centerY = pos[1] * tileH + tileH // 2
        for halfSize, alpha in layers:
            rect.append(((pg.Rect(
                centerX - halfSize,
                centerY - halfSize,
                halfSize * 2,
                halfSize * 2,)),
                alpha
            ))
    
    for rectangle, alpha in rect:
        pg.draw.rect(overlay, (0, 0, 0, alpha), rectangle)

    screen.blit(overlay, (0, 0))

def move(player=player1):
    global running, maze
    direction = (1,0), (0,1), (0,-1), (-1,0)
    x, y = player.pos[0], player.pos[1]
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_w:
                player.move("up", maze.maze)
            elif event.key == pg.K_s:
                player.move("down", maze.maze)
            elif event.key == pg.K_a:
                player.move("left", maze.maze)
            elif event.key == pg.K_d:
                player.move("right", maze.maze)
            elif event.key == pg.K_SPACE:
                for place in direction:
                    if maze.maze[y - place[1]][x - place[0]] == TileType.CHEST:
                        for chest in maze.chests:
                            if chest.pos == [x - place[0], y - place[1]]:
                                player.open(chest)
                                print("right chest", chest.__dict__)
                            else:
                                print("wrong chest", chest.__dict__)

            elif event.key == pg.K_LEFT:
                player.itemShiftLeft()
            elif event.key == pg.K_RIGHT:
                player.itemShiftRight
            if event.key == pg.K_ESCAPE:
                running = False

def randomNonWall(maze):
    while True:
        x = random.randint(0, 36)
        y = random.randint(0, 24)
        if maze[y][x] == TileType.FLOOR:
            return [x, y]

pg.display.set_caption("Dungeon Crawl")
enemies = [
    Enemy(enemiesImg, randomNonWall(maze.maze)),
    Enemy(enemiesImg, randomNonWall(maze.maze)),
    Enemy(enemiesImg, randomNonWall(maze.maze))
]
print("done")
print(enemies[0].pos, enemies[1].pos, enemies[2].pos)

clicks = 0
start = time.time()
running = True
while running:
    for y in range(25):
        for x in range(37):
            if maze.maze[y][x] == TileType.WALL:
                screen.blit(floorImg, (x * w//37, y * h//25))
            elif maze.maze[y][x] == TileType.FLOOR:
                screen.blit(wallImg, (x * w//37, y * h//25))
            elif maze.maze[y][x] == TileType.DOOR:
                screen.blit(doorImg, (x * w//37, y * h//25))
            elif maze.maze[y][x] == TileType.CHEST:
                for chest in maze.chests:
                    if chest.pos == [x,y]:
                        if chest.opened:
                            screen.blit(openImg, (x * w//37, y * h//25))
                        else:
                            screen.blit(closedImg, (x * w//37, y * h//25))
            elif maze.maze[y][x] == TileType.PLAYER:
                screen.blit(player1.icon, (x * w//37, y * h//25))
            elif maze.maze[y][x] == TileType.ENEMY:
                screen.blit(enemies[0].icon, (x * w//37, y * h//25))
            elif maze.maze[y][x] == TileType.ROUTE:
                screen.blit(routeImg, (x * w//37, y * h//25))
            else:
                screen.blit(wallImg, (x * w//37, y * h//25))

    for enemy in enemies:
        if clicks%60 == 0:
            action = enemy.proximityCheck(player1)
        
    move()
    if (player1.pos == [35, 24]) or (player1.health <= 0):
        displayReveal([player1.pos, (37,25,3), enemies[0].pos, enemies[1].pos, enemies[2].pos])
        if player1.health == 0:
            text = font.render('You Died!', True, pg.Color('white'))
        else:
            text = font.render('You Win!', True, pg.Color('white'))
        for i in range(player1.health):
            screen.blit(healthBarYImg, (i * w//(37*2), 5))
        screen.blit(text, [w//2 - 50, h//2])
        screen.blit(player1.icon, (player1.pos[0] * w//37, player1.pos[1] * h//25))
        screen.blit(enemies[0].icon, (enemies[0].pos[0] * w//37, enemies[0].pos[1] * h//25))
        screen.blit(enemies[1].icon, (enemies[1].pos[0] * w//37, enemies[1].pos[1] * h//25))
        screen.blit(enemies[2].icon, (enemies[2].pos[0] * w//37, enemies[2].pos[1] * h//25))
        end = time.time()
        timeTaken = str(round(end-start, 2))
        timeTaken = font.render(timeTaken, True, pg.Color('white'))
        screen.blit(timeTaken, [36*(w//37)-50,10])

        pg.display.flip()
        time.sleep(5)
        running = False
        continue
    displayReveal([player1.pos, (37,25,3), enemies[0].pos, enemies[1].pos, enemies[2].pos])
    screen.blit(player1.icon, (player1.pos[0] * w//37, player1.pos[1] * h//25))
    screen.blit(emptyItem, (36//2*w//37,0))
    for enemy in enemies:
        screen.blit(enemy.icon, (enemy.pos[0] * w//37, enemy.pos[1] * h//25))
        if clicks%17 == 0:
            check = enemy.proximityCheck(player1)
            if check == "chase":
                enemy.chase(player1, maze.maze)
            else:
                enemy.patrol(maze.maze)
            if enemy.pos == player1.pos:
                player1.takeDamage(1)
    for i in range(player1.health):
        screen.blit(healthBarYImg, (i * w//(37*2), 5))

    end = time.time()
    timeTaken = str(round(end-start, 2))
    timeTaken = font.render(timeTaken, True, pg.Color('white'))
    screen.blit(timeTaken, [36*(w//37)-50,10])
    
    pg.display.flip()
    deltaTime = clock.tick(60) / 1000  # convert ms to seconds

    clicks+=1

print(maze.maze)

pg.quit()