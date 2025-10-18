import serial
import pygame
import math

# ---------------- Serial Setup ----------------
ser = serial.Serial('COM4', 9600)  # Replace with your Arduino port

# ---------------- PyGame Setup ----------------
pygame.init()
width, height = 600, 600
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()
center = (width//2, height//2)

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 100, 0)

# Store previous points for fading trail
points = []

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fade effect
    fade_surface = pygame.Surface((width, height))
    fade_surface.set_alpha(40)
    fade_surface.fill(BLACK)
    screen.blit(fade_surface, (0, 0))

    # Draw radar circles
    for r in range(50, 300, 50):
        pygame.draw.circle(screen, DARK_GREEN, center, r, 1)

    # Draw radar cross lines
    pygame.draw.line(screen, DARK_GREEN, (center[0], 0), (center[0], height), 1)
    pygame.draw.line(screen, DARK_GREEN, (0, center[1]), (width, center[1]), 1)

    # Read serial data
    while ser.in_waiting > 0:
        line = ser.read_until(b'.').decode().strip()
        print(line)
        if ',' in line:
            try:
                angle_str, dist_str = line.split(',')
                angle = float(angle_str)
                distance = float(dist_str)
                if distance > 0:  # Ignore -1 readings
                    r = (distance / 200) * 250  # map distance to pixels
                    a = math.radians(angle - 90)
                    x = center[0] + r * math.cos(a)
                    y = center[1] + r * math.sin(a)
                    points.append((x, y))
            except:
                pass

    # Draw sweep line (current angle)
    if points:
        last_point = points[-1]
        pygame.draw.line(screen, GREEN, center, last_point, 2)

    # Draw all points with fading trail
    for i, (x, y) in enumerate(points):
        alpha = max(255 - i*5, 0)
        s = pygame.Surface((10, 10), pygame.SRCALPHA)
        s.fill((0, 255, 0, alpha))
        screen.blit(s, (x-5, y-5))

    # Limit trail length
    if len(points) > 50:
        points.pop(0)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
