import pygame
from logger import log_event
import random
from circleshape import CircleShape
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            aster_one_velocity = self.velocity.rotate(random_angle)
            aster_two_velocity = self.velocity.rotate(-random_angle)
            aster_new_radius = self.radius - ASTEROID_MIN_RADIUS

            aster_one = Asteroid(self.position.x, self.position.y, aster_new_radius)
            aster_one.velocity = aster_one_velocity * 1.2

            aster_two = Asteroid(self.position.x, self.position.y, aster_new_radius)
            aster_two.velocity = aster_two_velocity * 1.2

