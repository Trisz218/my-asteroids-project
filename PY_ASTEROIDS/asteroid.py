import pygame
import random
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
from logger import log_event

class Asteroid(CircleShape):
 
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.hit = False
        self.hit_timer = 0

    def draw(self, screen):
        pygame.draw.circle(screen, "cyan", self.position, self.radius, 0)
        
        # eyes for happy/sad face
        eye_offset_x = self.radius * 0.4
        eye_offset_y = self.radius * 0.3
        eye_radius = self.radius * 0.1
        
        left_eye = ((self.position.x - eye_offset_x),
                    (self.position.y - eye_offset_y)
        )
        
        right_eye = ((self.position.x + eye_offset_x),
                    (self.position.y - eye_offset_y)
        )
        
        pygame.draw.circle(screen, "black", left_eye, eye_radius, 0)
        pygame.draw.circle(screen, "black", right_eye, eye_radius, 0)
                    
        # mounth area for happy/sad face
        mouth_rectangle = pygame.Rect(
            self.position.x - self.radius * 0.5,
            self.position.y - self.radius * 0.2,
            self.radius,
            self.radius * 0.8       
        )
        
        if self.hit == True:
            # sad face
            pygame.draw.arc(screen, "black", mouth_rectangle, 0, 3.14, LINE_WIDTH)
        
        else:
            # happy face
            pygame.draw.arc(screen, "black", mouth_rectangle, 3.14, 6.28, LINE_WIDTH)
            
        
    def update(self, dt):
        # moves in straight line at constant speed
        self.position += self.velocity * dt
        
        # countdown after being hit to show sad face
        if self.hit == True:
            self.hit_timer -= dt
            
            if self.hit_timer <= 0:
                self.split()
        
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        # generate random angle degree
        angle = random.uniform(20, 50)
        
        velocity1 = self.velocity.rotate(angle)
        velocity2 = self.velocity.rotate(-angle) 
        
        old_radius = self.radius
        new_radius = old_radius - ASTEROID_MIN_RADIUS 
        
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        
        asteroid1.velocity1 = velocity1 * 1.2
        asteroid2.velocity2 = velocity2 * 1.2
        
    # to see change happy to sad face for 2 seconds then dies or splits
    def hit_by_bullet(self):
        self.hit = True
        self.hit_timer = 0.2