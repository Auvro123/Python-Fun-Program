import pygame
pygame.init()
window = pygame.display.set_mode((1200,400))
track = pygame.image.load('track6.png')
car = pygame.image.load('tesla.png')
car = pygame.transform.scale(car, (30, 60))
car_x = 150
car_y = 250
cam_x_offset = 0
cam_y_offset = 0
focal_distance = 25
direction = 'up'
clock = pygame.time.Clock()
running = True

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
     #ditect road       
    cam_x = car_x+ cam_x_offset +15
    cam_y = car_y+cam_y_offset+15
    up_pix = window.get_at((cam_x, cam_y-focal_distance))[0]
    down_pix = window.get_at((cam_x, cam_y+focal_distance))[0]
    right_pix = window.get_at((cam_x +focal_distance , cam_y))[0]
    print (up_pix, right_pix, down_pix)
    if direction == 'up' and up_pix !=255 and right_pix == 255:
        direction = 'right'
        cam_x_offset = 30
        car = pygame.transform.rotate( car, -90)
    if direction == 'right' and right_pix !=255 and down_pix == 255:
        direction = 'down'
        car_x = car_x + 30
        cam_x_offset = 0
        cam_y_offset = 30
        car = pygame.transform.rotate( car, -90)
    if direction == 'down' and down_pix !=255 and right_pix == 255:
        direction = 'right'
        car_y = car_y + 30
        cam_y_offset = 0
        cam_x_offset = 30
        car = pygame.transform.rotate( car, 90)
    if direction == 'right' and right_pix !=255 and up_pix == 255:
        direction = 'up'
        car_x = car_x + 30
        cam_x_offset = 0
        car = pygame.transform.rotate( car, 90)
        
        #drive
    if direction == 'up' and up_pix == 255:
        car_y = car_y - 2
    if direction == 'right' and right_pix ==255:
        car_x = car_x + 2
    if direction == 'down' and down_pix == 255:
        car_y = car_y + 2
    
    window.blit(track,(0,0))
    window.blit(car,(car_x, car_y))
    pygame.draw.circle(window,(0,255,0),(cam_x, cam_y),5,5)
    pygame.display.update()