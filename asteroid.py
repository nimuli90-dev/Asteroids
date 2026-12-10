import pygame
import random
from circleshape import *
from constants import LINE_WIDTH
from constants import *
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)


    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return 100
        log_event("asteroid_split")
        old_radius = self.radius
        random_direction = random.uniform(20, 50)
        value1 = self.velocity.rotate(random_direction)
        value2 = self.velocity.rotate(-random_direction)
        new_radius = old_radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid1.velocity = value1 * 1.2
        asteroid2.velocity = value2 * 1.2
        return 0