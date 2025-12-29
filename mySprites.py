import pygame, random


class Space(pygame.sprite.Sprite):

    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("spaceship.png")#spaceship
        self.rect = self.image.get_rect()
        self.rect.centerx = 640 // 2#positsion of spaceship
        self.rect.centery = (480 // 2) + 150

    def update(self):
      if self.rect.centerx > 584:#if the spaceship goes offscreen
          self.rect.centerx = 584
      elif self.rect.centerx < 50:
          self.rect.centerx = 50
      speed=8#speed of moving the spaceshipe left and right
      key=pygame.key.get_pressed()#to hold the key to move left and right
      if key[pygame.K_LEFT]:
        self.rect.x-=speed
      elif key[pygame.K_RIGHT]:
        self.rect.x+=speed
      
    def return_value(self):
      return (self.rect.centerx,self.rect.top)


class Label(pygame.sprite.Sprite):

    def init(self, message, x_y_center):
        pygame.sprite.Sprite.init(self)
        self.font = pygame.font.SysFont("None", 30)
        self.text = message
        self.center = x_y_center

    def set_text(self, message):
        self.text += 1

    def update(self):
        self.image = self.font.render(self.text, 1, (0, 0, 0))
        self.rect = self.image.get_rect()
        self.rect.center = self.center


class Asteroid(pygame.sprite.Sprite):

    def __init__(self, screen):
        # Call the parent init() method
        pygame.sprite.Sprite.__init__(self)

        # Set the image and rect attributes for the bricks
        self.image = pygame.image.load("asteroid.png")
        self.rect = self.image.get_rect()
        self.rect.centerx = random.randrange(0, screen.get_width())
        self.rect.centery = (-50)
    def set_pos(self, position,):
      self.rect.center = position
        
    def update(self):
      self.rect.top+=5#speed of astroid moving down
     

class Laser(pygame.sprite.Sprite):

    def __init__(self,screen):
      pygame.sprite.Sprite.__init__(self)
      self.image = pygame.image.load("laser.png")
      self.rect=self.image.get_rect()
      self.rect.center = (-100, -100)#the initial location of the laser
      self.__moving = False
    def shoot(self):
      self.__moving=True
    def set_pos(self,position):
      self.rect.center = position
    def update(self):
      if self.__moving:
        self.rect.centery-=100
      if self.rect.centery<0:#moving the laser off screen once it goes all the way up so that it will not hit the asteroids
        self.rect.centerx=1000
        
      
      

class Score(pygame.sprite.Sprite):

  def __init__(self, screen,score):
      pygame.sprite.Sprite.__init__(self)
      self.image = pygame.image.load("score.png")
      self.rect = self.image.get_rect()
      self.rect.centerx = screen.get_width()-150#position of score
      self.rect.centery = screen.get_height()-25
      self.score=0
      
      

class Hearts(pygame.sprite.Sprite):
   def __init__(self,screen):
    pygame.sprite.Sprite.__init__(self)
    self.image = pygame.image.load("heart.png")
    self.rect = self.image.get_rect()
    self.rect.centerx = screen.get_width()-600
    self.rect.centery = screen.get_height()-25
    

class Score1(pygame.sprite.Sprite):

    def __init__(self,screen):
        
        # Call the parent __init__() method
        pygame.sprite.Sprite.__init__(self)

        # Load our custom font, and initialize the starting score.
        self.__font = pygame.font.SysFont("Times", 30)
        self.__player_score = 0

    def player_scored(self):
        
        self.__player_score += 1

    def winner(self):
       
        if self.__player_score == 1:
            return 1
        else:
            return 0


    def get_score(self):
      return self.__player_score
    def update(self):
        '''This method will be called automatically to display
        the current score at the top of the game window.'''
        message = "%d" % (self.__player_score)
        self.image = self.__font.render(message, 1, (255,255,255))
        self.rect = self.image.get_rect()
        self.rect.center = (560, 455)

class Endscore(pygame.sprite.Sprite):
  def __init__(self,screen,num):
    pygame.sprite.Sprite.__init__(self)
    self.__font = pygame.font.SysFont("Times", 30)
    self.__player_score = num
    self.__end=False

  def set_end(self):
    self.__end=True

  def scoreup(self,num):
    self.__player_score = num

  def update(self):
    if self.__end==True:
      message = "%d" % (self.__player_score)
      self.image = self.__font.render(message, 1, (255,255,255))
      self.rect = self.image.get_rect()
      self.rect.center = (350, 274)
    
    
    

