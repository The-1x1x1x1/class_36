import pygame
import random

sw,sh=500,400
ms=5
fs=72

pygame.init()
bgimg=pygame.transform.scale(pygame.image.load("C:/Users/Mira Rana/OneDrive/Pictures/sfoth.jpg"),(sw,sh))

font=pygame.font.SysFont("Comic Sans Serif",fs)

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color,h ,w):
        super().__init__()
        self.image=pygame.Surface([w,h])
        self.image.fill(pygame.Color('dodgerblue'))
        pygame.draw.rect(self.image, color, pygame.Rect(0,0,w,h))
        self.rect=self.image.get_rect()
    def move(self, xchange, ychange):
        self.rect.x=max(min(self.rect.x + xchange, sw-self.rect.w),0)
        self.rect.y=max(min(self.rect.y + ychange, sh-self.rect.h),0)

screen=pygame.display.set_mode((sw,sh))
pygame.display.set_caption("1x1x1x1 and telamon battle!!!!")
all_sprites=pygame.sprite.Group()

sprite1=Sprite(pygame.Color('yellow'),20,30)
sprite1.rect.x,sprite1.rect.y = random.randint(0,sw-sprite1.rect.w,), random.randint(0,sh-sprite1.rect.h)
all_sprites.add(sprite1)

sprite2=Sprite(pygame.Color('green'),20,30)
sprite2.rect.x,sprite2.rect.y = random.randint(0,sw-sprite2.rect.w,), random.randint(0,sh-sprite2.rect.h)
all_sprites.add(sprite2)

running,won=True,False
clock=pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT or (event.type==pygame.KEYDOWN and event.key==pygame.K_x):
            running=False
    if not won:
        keys = pygame.key.get_pressed()
        xchange=(keys[pygame.K_RIGHT]-keys[pygame.K_LEFT])*ms
        ychange=(keys[pygame.K_DOWN]-keys[pygame.K_UP])*ms
        sprite1.move(xchange,ychange)
        if sprite1.rect.colliderect(sprite2.rect):
            all_sprites.remove(sprite2)
            won=True
    
    screen.blit(bgimg,(0,0))
    all_sprites.draw(screen)

    if won:
        win_text=font.render("You win! yay!!!!", True, pygame.Color("#9DDEFF"))
        screen.blit(win_text, ((sw-win_text.get_width())//2,(sh-win_text.get_height())//2))

    pygame.display.flip()
    clock.tick(90)

pygame.quit