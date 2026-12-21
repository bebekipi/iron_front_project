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
    return pygame.transform.scale(image, (width , height))

#lvl 1 bg
bg_lvl1 = load_image("assets/img/bg_lvl1.jpeg")
base_lvl1 = load_image("assets/img/base_lvl1.png")

#player sprites
player_ak = load_sprite("assets/img/p_ak.jpeg")
player_m60 = load_sprite("assets/img/p_m60.jpeg")
player_rpg = load_sprite("assets/img/p_rpg.jpeg")
player_tank = load_sprite("assets/img/p_tank.jpeg")

#enemy sprites
enemy_ak = load_sprite("assets/img/e_ak.jpeg")
enemy_m60 = load_sprite("assets/img/e_m60.jpeg")
enemy_rpg = load_sprite("assets/img/e_rpg.jpeg")
enemy_tank = load_sprite("assets/img/e_tank.jpeg")

#menu assets
menubg = load_image("assets/img/menu.jpg")
butt_img = pygame.image.load("assets/img/bulletbtn.png")
butt_img = pygame.transform.smoothscale(butt_img, (320,90))

title_font = pygame.font.Font(None, 150)
butt_font = pygame.font.Font(None, 50)

start_rect = butt_img.get_rect(center=(wi // 2, 500))
quit_rect = butt_img.get_rect(center=(wi // 2, 640))

game_state ="menu"

def draw_text(text, font, color, center):
    surface = font.render(text, True, color)
    screen.blit(surface, surface.get_rect(center=center))

def draw_butt(rect, text):
    screen.blit(butt_img, rect)
    draw_text(text, butt_font, (255,255,255), rect.center)


#---- mainloop----#
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if game_state == "menu":
                if start_rect.collidepoint(event.pos):
                    game_state = "playing"
                elif quit_rect.collidepoint(event.pos):
                    running = False

    if game_state == "menu":
        screen.blit(menubg, (0,0))
        draw_text("IRON FRONT", title_font, (60,50,30), (wi // 2+4, 224))
        draw_text("IRON FRONT", title_font, (255,255,255), (wi // 2, 220))
        draw_butt(start_rect, "start")
        draw_butt(quit_rect, "quit")
    elif game_state =="playing":
        #menempatkan bg dibawah base
        screen.blit(bg_lvl1, (0,0))
        screen.blit(base_lvl1, (0,0))

    players = [player_ak, player_m60, player_rpg, player_tank]
    enemies = [enemy_ak, enemy_m60, enemy_rpg, enemy_tank]

    x = 350
    for sprite in players:
        screen.blit(sprite, (x,250))
        x += 150

    x = 350
    for sprite in enemies:
        screen.blit(sprite, (x, 450))
        x += 150

    pygame.display.flip()
    clock.tick(FPS)
pygame.quit