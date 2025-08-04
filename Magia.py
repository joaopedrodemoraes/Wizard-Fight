import pygame as pg
class Magia:
    def __init__(self, x, y, direcao, sprites, velocidade=12):
        self.sprites = sprites
        self.frame = 0
        self.max_frame = len(sprites)
        self.image = self.sprites[self.frame]
        
        self.rect = self.image.get_rect(center=(x, y))

        # HITBOx
        self.hitbox = pg.Rect(0, 0, 120, 70) 
        self.hitbox.center = self.rect.center
        
        self.direcao = direcao 
        self.velocidade = velocidade * direcao
        self.ativo = True
        self.dano = 10
        self.contador_frames = 0
        self.ja_reduziu_vel = False


    def mover(self):
        self.rect.x += self.velocidade
        self.hitbox.center = self.rect.center

        self.contador_frames += 1
        if self.contador_frames >= 5:
            self.contador_frames = 0
            if self.frame < self.max_frame - 1:
                self.frame += 1
                self.image = self.sprites[self.frame]
            else:
                self.ativo = False

        if self.rect.right < 0 or self.rect.left > 980:
            self.ativo = False

    def desenhar(self, tela):
        if self.ativo:
            imagem = self.image
            if self.direcao == -1:
                imagem = pg.transform.flip(self.image, True, False)
            tela.blit(imagem, self.rect)