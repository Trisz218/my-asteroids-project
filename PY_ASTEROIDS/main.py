import pygame
import sys
from constants import *
from player import Player 
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from logger import log_state, log_event


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.vernum}")
    print(f"Screen width: {SCREEN_WIDTH} \nScreen height: {SCREEN_HEIGHT}")

    # initialize pygame 
    pygame.init()
    
    # get new instance of GUI window
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # create a Clock object
    clock = pygame.time.Clock()
    
    # set delta (dt) to zero
    dt = 0
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    # AsteroidField only needs to update, not draw
    AsteroidField.containers = (updatable, )
    Shot.containers = (shots, updatable, drawable)
    
    
    # player's ship    
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    player = Player(x, y)
    
    # create the asteroid field object
    asteroid_field = AsteroidField()
    
     #Event loop to process the pygame event queue
    while True:
          log_state()
          for event in pygame.event.get():
              if event.type == pygame.QUIT:
                  return
          # fill screen with black color (RGB: 0,0,0)
          screen.fill("black")     
     
          # re-render player on screen each frame
          # replaced player. with drawable group
          for item1 in drawable:
              item1.draw(screen)
          
          # flip the screen
          pygame.display.flip()
          
          # limit to 60 frame per second (FPS)
          clock.tick(60)
          dt = (clock.tick(60) / 1000)
          print(f"delta time: {dt}")
          
          # replaced player. with updatable group
          updatable.update(dt)
          
          for item2 in asteroids:
              if player.collides_with(item2):
                  log_event("player_hit")
                  print("Game over!")
                  sys.exit()
                  
          for asteroid in asteroids:
              for shot in shots:
                  if asteroid.collides_with(shot):
                      log_event("asteroid_shot")
                      shot.kill()
                      asteroid.hit_by_bullet()
                  
              
          

          

if __name__ == "__main__":
    main()
