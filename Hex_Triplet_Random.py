import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Random Hex Triplets")

# Font setup
font = pygame.font.SysFont('monospace', 72, bold=True)

def generate_random_triplet():
    """Generate three random hex values between 00 and FF"""
    hex1 = random.randint(0, 255)
    hex2 = random.randint(0, 255)
    hex3 = random.randint(0, 255)
    return hex1, hex2, hex3

def hex_to_rgb(hex1, hex2, hex3):
    """Convert hex values to RGB color"""
    return (hex1, hex2, hex3)

def main():
    clock = pygame.time.Clock()
    running = True
    
    # Initialize with first random triplet
    current_triplet = generate_random_triplet()
    last_update_time = pygame.time.get_ticks()
    update_interval = 4000  # 4 seconds in milliseconds
    
    while running:
        current_time = pygame.time.get_ticks()
        
        # Check if 4 seconds have passed
        if current_time - last_update_time >= update_interval:
            current_triplet = generate_random_triplet()
            last_update_time = current_time
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        
        # Unpack the current triplet
        hex1, hex2, hex3 = current_triplet
        
        # Format as hex triplet
        time_str = f"{hex1:02X}_{hex2:02X}_{hex3:02X}"
        
        # Calculate background color
        bg_color = hex_to_rgb(hex1, hex2, hex3)
        
        # Fill screen with background color
        screen.fill(bg_color)
        
        # Render time text
        text_surface = font.render(time_str, True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=(WIDTH//2, HEIGHT//2))
        
        # Draw a semi-transparent box behind the text
        box_rect = text_rect.inflate(40, 20)
        box_surface = pygame.Surface((box_rect.width, box_rect.height), pygame.SRCALPHA)
        box_surface.fill((0, 0, 0, 128))  # Semi-transparent black
        screen.blit(box_surface, box_rect)
        
        # Draw the text
        screen.blit(text_surface, text_rect)
        
        # Update display
        pygame.display.flip()
        
        # Cap at 60 FPS
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
