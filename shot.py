import pygame
from circleshape import *
from constants import SHOT_RADIUS
from constants import LINE_WIDTH
from constants import SCREEN_HEIGHT, SCREEN_WIDTH

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)


    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
        self.is_off_screen()

    def is_off_screen(self):
        if self.position.x > SCREEN_WIDTH or self.position.x < 0:
            self.kill()
        if self.position.y > SCREEN_HEIGHT or self.position.y < 0:
            self.kill()