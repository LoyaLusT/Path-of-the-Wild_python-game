import pygame
from Settings import *

class Sprite():
    def __init__(self, pos, rect_color=(180,180,255), resize_factor=None, image_url=None, rect_size=(16,16)): 
        self.pos = pos
        self.image_url = image_url
        self.rect_color = rect_color

        if self.image_url != None:
            self.sprite = pygame.image.load(self.image_url).convert_alpha()
        else:
            self.sprite = pygame.Rect(pos, rect_size)

        # if resize_factor != None and image_url != None or resize_factor != 1:
        #     self.sprite = pygame.transform.scale(self.sprite, (self.sprite.get_width*resize_factor, self.sprite.get_height*resize_factor))
        # self.image_scaled = pygame.transform.scale(self.image, (self.image.get_width() * scaling, self.image.get_height() * scaling))

    # def update(self):
    #     hitbox = pygame.Rect(self.pos[0], self.pos[1], self.image_scaled.get_width(), self.image_scaled.get_height())
    #     collision = hitbox.collidepoint(pygame.mouse.get_pos())
    #     return collision
    
    def draw(self):
        if self.image_url != None:
            screen.blit(self.sprite, self.pos)
        else:
            pygame.draw.rect(screen, self.rect_color, self.sprite)


class Player(Sprite):
    def __init__(self, pos, rect_color=(180,180,255), resize_factor=None, image_url=None, rect_size=(16,16)):
        super().__init__(pos, rect_color, resize_factor, image_url, rect_size)
        self.sprite = pygame.Rect(pos, rect_size)
        self.speed = 0                         # текущая скорость (пикс/сек)
        self.max_speed = 64                   # максимальная скорость
        self.acceleration = 512              # ускорение (пикс/с²)
        self.friction = 384                 # замедление (трение) (пикс/с²)

    def move(self, delta_time):
        keys = pygame.key.get_pressed()
        direction = 0

        if keys[pygame.K_d]:
            direction += 1
        if keys[pygame.K_a]:
            direction -= 1

        if direction != 0:
            # Ускоряемся в сторону движения
            self.speed += direction * self.acceleration * delta_time
            # Ограничиваем скорость по модулю максимальной
            if self.speed > self.max_speed:
                self.speed = self.max_speed
            if self.speed < -self.max_speed:
                self.speed = -self.max_speed
        else:
            # Если клавиши нет — плавно тормозим (снимаем скорость к 0)
            if self.speed > 0:
                self.speed -= self.friction * delta_time
                if self.speed < 0:
                    self.speed = 0
            elif self.speed < 0:
                self.speed += self.friction * delta_time
                if self.speed > 0:
                    self.speed = 0


        x, y = self.pos
        x += self.speed * delta_time
        self.pos = (x, y)

        if isinstance(self.sprite, pygame.Rect):
            self.sprite.topleft = self.pos

# player = Player(pos=(180,180), resize_factor=None, image_url='Data/textures/Entities/Minecart/minecart.png')
player = Player(pos=(180,180), rect_color=(255,0,0), rect_size=(32, 64))