'''Flappy Bird'''
import pygame
import random

pygame.init()
screen = pygame.display.set_mode((1440, 790))
clock = pygame.time.Clock()
running = True
dt = 0

class Bird(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('bird.png')
        self.rect = pygame.Rect(686, 371, 68, 48)
        self.strength = 0
        self.speed = -5

class Pipe(pygame.sprite.Sprite):
    def __init__(self, angle, height):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.transform.rotate(pygame.image.load('pipe.png'), angle)
        self.rect = pygame.Rect(1440, height, 104, 790)

bird = Bird()
pipes = pygame.sprite.Group()
pipe_spawnrate = 60
frame_counter = 0
score = 0
past_keys = {}

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE] and not past_keys[pygame.K_SPACE]:
        bird.strength = -700

    if bird.rect[1] > -48 or bird.strength > 0:
        bird.rect.move_ip(0, bird.strength * dt)

    if frame_counter % pipe_spawnrate == 0:
        height = random.randint(284, 746)
        pipe = Pipe(0, height)
        pipes.add(pipe)
        pipe = Pipe(180, height - 1030)
        pipes.add(pipe)

    past_keys = keys
    bird.strength += 35
    screen.fill('sky blue')
    for pipe in pipes:
        pipe.rect.move_ip(bird.speed, 0)
        if pipe.rect[0] < -104:
            pygame.sprite.Sprite.kill(pipe)
        else:
            screen.blit(pipe.image, pipe.rect)
    screen.blit(bird.image, bird.rect)
    if frame_counter > 754 / -bird.speed:
        score = int((frame_counter - 754 / -bird.speed) / pipe_spawnrate) + 1
    for i in range(len(str(score))):
        screen.blit(pygame.image.load('numbers.png'), (720 - 30 * len(str(score)) + 60 * i, 50), (0, int(str(score)[i]) * 87, 57, 87))

    if bird.rect[1] >= 1372 or pygame.sprite.spritecollideany(bird, pipes):
        running = False
    pygame.display.flip()

    dt = clock.tick(60) / 1000
    frame_counter += 1

pygame.quit()