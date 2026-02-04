import pygame
import sys

class  Game:
    def __init__(self): # this init function is just the program as a whole kind of
        pygame.init()
        self.screen=pygame.display.set_mode((640,480))
        pygame.display.set_caption("Ninja Game")
        self.clock=pygame.time.Clock()        

        self.img=pygame.image.load('data/images/clouds/cloud_1.png')
        self.img.set_colorkey((0,0,0)) # makes the imahe transparent and removes background colors

        self.img_pos=[160,260]

        self.movement=[False,False]

        self.collision_area=pygame.Rect(50,50,300,50) #The blue rectangle box
    def run(self):
        while True:
            self.screen.fill((14,219,248))
            img_r=pygame.Rect(self.img_pos[0],self.img_pos[1],self.img.get_width(),self.img.get_height())

            if img_r.colliderect(self.collision_area):
                pygame.draw.rect(self.screen,(0,100,255),self.collision_area)
            else:
                pygame.draw.rect(self.screen,(0,50,255),self.collision_area)

            self.img_pos[1]+=(self.movement[1]-self.movement[0])*5 # boolean turns into integars for addition #this essentally just moves the object, we subtract the movements so we can go up or down
            self.screen.blit(self.img,self.img_pos)#blit adds surfaces on top of each other
            
            for event in pygame.event.get(): #this loop is to handle any user input
                if event.type==pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type==pygame.KEYDOWN:#if you press down on ANY key
                    if event.key==pygame.K_UP:
                        self.movement[0]=True
                    if event.key==pygame.K_DOWN: #if the down arrow key is clicked
                        self.movement[1]=True
                  
                if event.type==pygame.KEYUP: #key up is when the key is lifted, so the booleans wont always be true
                    if event.key==pygame.K_UP:
                        self.movement[0]=False
                    if event.key==pygame.K_DOWN:
                        self.movement[1]=False
                   
            pygame.display.update()
            self.clock.tick(60)

Game().run()