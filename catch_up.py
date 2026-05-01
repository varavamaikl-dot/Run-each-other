from pygame import *

x1 = 50
y1 = 100
x2 = 50
y2 = 10

window = display.set_mode((700, 500))
display.set_caption('Догонялки')
background = transform.scale(image.load('background.png'), (700, 500))

sprite1 = transform.scale(image.load('sprite1.png'), (100, 100))
sprite2 = transform.scale(image.load('sprite2.png'), (100, 100))

clock = time.Clock()
FPS = 60
game = True
while game:
    clock.tick(FPS)
    window.blit(background, (0, 0))
    window.blit(sprite1, (x1, y1))
    window.blit(sprite2, (x2, y2))

    keys_pressed = key.get_pressed()
    if keys_pressed[K_LEFT]:
        x1 -= 10
    if keys_pressed[K_RIGHT]:
        x1 += 10
    if keys_pressed[K_UP]:
        y1 -= 10
    if keys_pressed[K_DOWN]:
        y1 += 10
    if keys_pressed[K_a]:
        x2 -= 10
    if keys_pressed[K_d]:
        x2 += 10
    if keys_pressed[K_w]:
        y2 -= 10
    if keys_pressed[K_s]:
        y2 += 10

    for e in event.get():
        if e.type == QUIT:
            game = False
    display.update()