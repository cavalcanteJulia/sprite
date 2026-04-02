import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

sprite_sheet = pygame.image.load("sprite.png").convert_alpha()

print(sprite_sheet.get_size())

cols = 8

frame_width = sprite_sheet.get_width() // cols
frame_height = sprite_sheet.get_height()

def get_frame(col):
    frame = pygame.Surface((50, 129), pygame.SRCALPHA)
    frame.blit(sprite_sheet, (0, 0),
               (col * 54, 0, 50, 129))
    return frame

# ✅ CRIAR FRAMES (CORRETO)
frames = []
for col in range(cols):
    frames.append(get_frame(col))

frame_index = 0
speed = 0.2

running = True
while running:
    screen.fill((255, 255, 255))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # animação
    frame_index += speed
    if frame_index >= len(frames):
        frame_index = 0

    frame = frames[int(frame_index)]

    scale = 2

    # diminuir tamanho
    frame = pygame.transform.scale(frame, (50 * scale, 129 * scale))

    screen.blit(frame, (300, 200))

    pygame.display.update()
    clock.tick(60)

pygame.quit()