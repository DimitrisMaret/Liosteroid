import pygame
import circleshape
from constants import LINE_WIDTH, SHOT_RADIUS

# Base class for game objects
class Shot(circleshape.CircleShape):
    def __init__(self, x: float, y: float) -> None:
            super().__init__(x, y, SHOT_RADIUS)

    
    def draw(self,screen):
            pygame.draw.circle(screen, "White", self.position, self.radius, LINE_WIDTH)
        
    def update(self,dt: float):
        self.position +=self.velocity*dt