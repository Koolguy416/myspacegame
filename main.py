'''
Sayyed Rahman
2022-12-06
game development- this game is called asteroid shooter. asteroid will come down on the screen and you will have to shoot them down. you have 1 live so make it count
'''
# I - Import and Initialize
import pygame, random, mySprites

pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((640, 480))
font=pygame.font.Font(None,30)



def main():
    '''This function defines the 'iypvypivrixy logic' for our game.'''
    # Display
    pygame.display.set_caption("Asteroid Shooter")#name of game

    # Entities
    background = pygame.image.load("background.png")#background
    screen.blit(background, (0, 0))
    pygame.mixer.music.load("background-music.mp3")
    pygame.mixer.music.play(-1)
    background = background.convert()
    spaceship = mySprites.Space()#initialize
    lasers=[]
    for i in range(3):
      lasers.append(mySprites.Laser(screen))
      laser = mySprites.Laser(screen)
    h=mySprites.Hearts(screen)
    asteroid = []
    for i in range(7):#how many asteroid come down on the screen
      asteroid.append(mySprites.Asteroid(screen))
      rocks = pygame.sprite.Group(asteroid)
    s = mySprites.Score(screen,score=0)
    s2= mySprites.Score1(screen)#score class
    es=mySprites.Endscore(screen,s2.get_score())


    allsprites = pygame.sprite.Group(s, rocks, spaceship,laser,s2,h)
    print(asteroid)
    # ACTION
    # Assign
    keepGoing = True
    clock = pygame.time.Clock()
    timeCounter = 0
    score=0#initial score
    collision = False

    # Loop
    while keepGoing:
        timeCounter += 1
        # Time
        clock.tick(30)

        # Events
        for event in pygame.event.get():
          if event.type == pygame.QUIT:
            keepGoing = False
          elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:#key for laser
              sound=pygame.mixer.Sound("gunshot.wav")#sound effect for laser
              sound.play(0)
              laser.set_pos(spaceship.return_value())
              laser.shoot()
              collision = True



        if timeCounter % 130 == 0:
          for i in range(random.randint(1, len(asteroid))):
            asteroid[i].set_pos((random.randint(190, 500), -50))#the astreroid comeing down
        if pygame.sprite.spritecollide(laser,rocks,False) and collision:
            s2.player_scored()
            collision = False
            score+=1
            collisionSprites = pygame.sprite.spritecollideany(laser, rocks)
            collisionSprites.set_pos((random.randint(190, 500), -150))





        if pygame.sprite.spritecollide(spaceship,rocks,True):
          keepGoing=False
          background = pygame.image.load("endscreen.png")#endscreen
          print(score)
          allsprites = pygame.sprite.Group(s, rocks, spaceship,laser,s2,h,es)#so the score can apper at the end
          es.set_end()
          screen.blit(background, (0, 0))
          background = background.convert()
          print("your dead")

        # Refresh screen
        allsprites.clear(screen, background)
        allsprites.update()
        es.scoreup(s2.get_score())
        allsprites.draw(screen)
        pygame.display.flip()


# Call the main function
main()
