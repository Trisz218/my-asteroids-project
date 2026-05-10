import pygame
from constants import LINE_WIDTH, SHOT_RADIUS
from circleshape import CircleShape

class Shot(CircleShape):
 
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    
    def draw(self, screen):
        pygame.draw.circle(screen, "red", self.position, SHOT_RADIUS, LINE_WIDTH)
        
    def update(self, dt):
        # moves in straight line at constant speed
        self.position += self.velocity * dt