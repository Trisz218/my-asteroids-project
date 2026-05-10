import pygame
from constants import *
from circleshape import CircleShape
from shot import Shot


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown_timer = 0
 
     # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
       
    def draw(self, screen):
        points = self.triangle()
        pygame.draw.polygon(screen, "orange", points, 0)
    
    # rotation is within 0-359
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
        
    def update(self, dt):
        keys = pygame.key.get_pressed()

        # A key: rotate left        
        if keys[pygame.K_a]:
            self.rotate(-dt)
            
        # D key: rotate right            
        if keys[pygame.K_d]:
            self.rotate(dt)
 
        # W key: moves up
        if keys[pygame.K_w]:
            self.move(-dt)
        
        # S key: moves down    
        if keys[pygame.K_s]:
            self.move(dt)          
   
        # Spacebar key: shots (bullets)    
        if keys[pygame.K_SPACE]:
            self.shoot()   
        # every time update is called on player
        #    decrease the shoot timer by dt    
        self.shot_cooldown_timer -= dt    
            
    # move in the direction the player is facing
    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector  
        
    def shoot(self):
        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
        if self.shot_cooldown_timer > 0:
            return
        else:
           self.shot_cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS 

        