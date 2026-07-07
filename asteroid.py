import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return "asteroid_split"
        else:
            log_event("asteroid_split")
            angel = random.uniform(20, 50)
            vol_1 = self.velocity.rotate(angel)
            vol_2 = self.velocity.rotate(-angel)
            new_rad = self.radius - ASTEROID_MIN_RADIUS
            astr_1 = Asteroid(self.position.x, self.position.y, new_rad)
            astr_2 = Asteroid(self.position.x, self.position.y, new_rad)
            astr_1.velocity = vol_1 * 1.2
            astr_2.velocity = vol_2 * 1.2
