import pygame
pygame.init()

wi = 1280
he = 720
FPS = 60
sprite_height = 90

screen = pygame.display.set_mode((wi, he))
pygame.display.set_caption("Iron Front")
clock = pygame.time.Clock()

#----Load Asets----
def load_image(path):
    '''resize gambar agar sesuai dengan ukuran screen'''
    image = pygame.image.load(path).convert_alpha()
    return pygame.transform.smoothscale(image, (wi, he))

def load_sprite(path, height = sprite_height):
    '''resize sprite agar menjaga rasio nya'''
    image = pygame.image.load(path).convert_alpha()
    width = round(image.get_width() * height /image.get_height()) 
    return pygame.transform.sclae(image, (width , height))

#lvl 1 bg
bg_lvl1 = load_image("assets/img/bg_lvl1.jpeg")
base_lvl1 = load_image("assets/img/base_lvl1.png")

#player sprites
player_ak = load_sprite("assets/img/p_ak.png")
player_m60 = load_sprite("assets/img/p_m60.png")
player_rpg = load_sprite("assets/img/p_rpg.png")
player_tank = load_sprite("assets/img/p_tank.png")

#enemy sprites
enemy_ak = load_sprite("assets/img/e_ak.png")
enemy_m60 = load_sprite("assets/img/e_m60.png")
enemy_rpg = load_sprite("assets/img/e_rpg.png")
enemy_tank = load_sprite("assets/img/e_tank.png")