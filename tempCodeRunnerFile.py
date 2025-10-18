import serial
import pygame
import math

# Setup serial port
ser = serial.Serial('COM4', 9600)  # Replace COM3 with your Arduino port

# PyGame setup
pygame.init()
width, height = 600, 600
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()
center = (width//2, height//2)

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fade effect
    fade_surface = pygame.Surface((width, height))
    fade_surface.set_alpha(40)  # transparency
    fade_surface.fill(BLACK)
    screen.blit(fade_surface, (0, 0))

    # Read serial data
    while ser.in_waiting > 0:
        line = ser.read_until(b'.').decode().strip()
        if ',' in line:
            try:
                angle_str, dist_str = line.split(',')
                angle = float(angle_str)
                distance = float(dist_str)
                
                # Map distance to pixels (max 200 cm → 250 pixels)
                r = (distance / 200) * 250
                a = math.radians(angle - 90)  # rotate 0° up
                
                x = center[0] + r * math.cos(a)
                y = center[1] + r * math.sin(a)
                
                # Draw line from center
                pygame.draw.line(screen, GREEN, center, (x, y), 1)
                # Draw point
                pygame.draw.circle(screen, GREEN, (int(x), int(y)), 5)
            except:
                pass

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
