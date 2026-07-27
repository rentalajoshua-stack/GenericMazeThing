import pygame as pg
import os

pg.init()

# window creation
screen = pg.display.set_mode((640*1.5,640))
clock = pg.time.Clock()

deltaTime = 0.1 # multiply time dependant maths with this 
bgImg = pg.image.load(r'C:\Users\vijay\OneDrive - King Edward VI Grammar School\Dungeon-Crawler\background.png').convert_alpha()
w, h = screen.get_size()
bgImg = pg.transform.scale(bgImg, (w, h))
screen.blit(bgImg, (0, 0))

icon = pg.image.load(r"C:\Users\vijay\OneDrive - King Edward VI Grammar School\Dungeon-Crawler\south-east.png")
icon = pg.transform.scale(icon, (128, 128))

class Player:
    def __init__(self,icon,pos):
        self.icon = icon
        self.pos = pos

    def displayPlayer(self):
        overlay = pg.Surface(screen.get_size(), pg.SRCALPHA)
        overlay.fill((0, 0, 0, 180))

        reveal_size = 150
        revealRect = pg.Rect(
            self.pos[0] - reveal_size // 2,
            self.pos[1] - reveal_size // 2,
            reveal_size,
            reveal_size
        )

        pg.draw.rect(overlay, (0, 0, 0, 0), revealRect)
        screen.blit(overlay, (0, 0))

        screen.blit(self.icon, (self.pos[0]-64, self.pos[1]-64))
        
p1 = Player(icon,[150,150])

pg.display.set_caption("Dungeon Crawl")
pg.display.set_icon(p1.icon)

running = True
while running:
    screen.blit(bgImg,(0,0))
    p1.displayPlayer()
    pg.display.flip()

    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    keys = pg.key.get_pressed()
    if keys[pg.K_w]:
        p1.pos[1] -= 100 * deltaTime
    if keys[pg.K_s]:
        p1.pos[1] += 100 * deltaTime
    if keys[pg.K_d]:
        p1.pos[0] += 100 * deltaTime
    if keys[pg.K_a]:
        p1.pos[0] -= 100 * deltaTime

    deltaTime = clock.tick(60)
    deltaTime = max(0.001, min(0.1, deltaTime))

pg.quit()