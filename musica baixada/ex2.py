import pygame
import random

pygame.init()

tela= pygame.display.set_mode((300,200))
pygame.display.set_caption('Tocando música')

pygame.mixer.music.load('musica.mp3')
pygame.mixer.music.play()
executando= True
while executando:
    for evento in pygame.event.get():
        if evento.type==pygame.QUIT:
            pygame.mixer.music.stop()
            executando=False
    r=random.randint(0,255)
    g=random.randint(0,255)
    b=random.randint(0,255)
    tela.fill((r,g,b)) 

    pygame.display.flip()

    pygame.time.Clock().tick(5)

pygame.quit()
