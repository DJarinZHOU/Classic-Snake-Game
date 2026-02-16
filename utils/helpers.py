import pygame
import os

def draw_text(text, font, color, surface, x, y, align="center"):
    textobj = font.render(text, 1, color)
    textrect = textobj.get_rect()
    if align == "center":
        textrect.center = (x, y)
    elif align == "left":
        textrect.topleft = (x, y)
    surface.blit(textobj, textrect)
    return textrect

def load_high_score():
    if os.path.exists("highscore.txt"):
        with open("highscore.txt", "r") as f:
            try:
                return int(f.read())
            except:
                return 0
    return 0

def save_high_score(score):
    current_high = load_high_score()
    if score > current_high:
        with open("highscore.txt", "w") as f:
            f.write(str(score))
