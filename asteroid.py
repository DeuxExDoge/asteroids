import pygame
import random

from logger import log_state, log_event
from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            old_radius = self.radius - ASTEROID_MIN_RADIUS
            log_event("asteroid_split")
            angle_random = random.uniform(20, 50)
            new_vector = self.velocity.rotate(angle_random)
            new_vector2 = self.velocity.rotate(-angle_random)
            new_asteroid = Asteroid(self.position.x, self.position.y, old_radius)
            new_asteroid2 = Asteroid(self.position.x, self.position.y, old_radius)
            new_asteroid.velocity = new_vector * 1.2
            new_asteroid2.velocity = new_vector2 * 1.2