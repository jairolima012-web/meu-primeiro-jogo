"""Gerar assets placeholders para o jogo Flappy Bird"""
import pygame
import os

pygame.init()

# Criar pasta de imagens
os.makedirs("imgs", exist_ok=True)

# Sprites dos pássaros (34x24 pixels cada)
largura_passaro, altura_passaro = 34, 24
for i in range(1, 4):
    superficie = pygame.Surface((largura_passaro, altura_passaro), pygame.SRCALPHA)
    pygame.draw.circle(superficie, (255, 200, 0), (largura_passaro//2, altura_passaro//2), 10)
    pygame.draw.polygon(superficie, (255, 100, 0), [(largura_passaro-5, altura_passaro//2-3), (largura_passaro, altura_passaro//2), (largura_passaro-5, altura_passaro//2+3)])
    pygame.image.save(superficie, f"imgs/bird{i}.png")

# Sprite do cano (52x320 pixels)
superficie_cano = pygame.Surface((52, 320))
superficie_cano.fill((0, 200, 0))
pygame.draw.rect(superficie_cano, (0, 150, 0), (0, 0, 52, 320), 3)
pygame.image.save(superficie_cano, "imgs/pipe.png")

# Sprite do chão/base (336x112 pixels)
superficie_chao = pygame.Surface((336, 112))
superficie_chao.fill((200, 100, 0))
for x in range(0, 336, 16):
    pygame.draw.line(superficie_chao, (150, 70, 0), (x, 0), (x + 8, 0), 2)
pygame.image.save(superficie_chao, "imgs/base.png")

# Sprite do fundo (288x512 pixels - céu azul claro)
superficie_fundo = pygame.Surface((288, 512))
superficie_fundo.fill((30, 144, 255))
# Adicionar nuvens simples
pygame.draw.ellipse(superficie_fundo, (255, 255, 255), (40, 40, 60, 30))
pygame.draw.ellipse(superficie_fundo, (255, 255, 255), (60, 30, 80, 40))
pygame.draw.ellipse(superficie_fundo, (255, 255, 255), (180, 100, 70, 35))
pygame.draw.ellipse(superficie_fundo, (255, 255, 255), (150, 350, 80, 40))
pygame.image.save(superficie_fundo, "imgs/bg.png")

print("✓ Todos os assets do jogo foram criados com sucesso!")
print("  - bird1.png, bird2.png, bird3.png")
print("  - pipe.png")
print("  - base.png")
print("  - bg.png")