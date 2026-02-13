from circleshape import CircleShape
from constants import LINE_WIDTH,ASTEROID_MIN_RADIUS
import pygame
import random
from logger import  log_event

class Asteroid(CircleShape) :
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius,LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius<ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")

        angle=random.uniform(20,50)
        newvel=self.velocity.rotate(angle)
        newvell=self.velocity.rotate(-angle)
        rad=self.radius-ASTEROID_MIN_RADIUS
        a1=Asteroid(self.x,self.y,rad)
        a1.velocity=newvel*1.2
        a2=Asteroid(self.x,self.y,rad)
        a2.velocity=newvell*1.2
