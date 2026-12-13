"""
My Buildathon 2 project (Pygame)
TODO: change this line to your game's name

Run (terminal inside the project-pygame folder):
    python game.py

This boilerplate already works: a start screen, a player you move with the arrow keys,
and a game-over screen. Fill in the TODOs to turn it into YOUR game.

Game states:  "start"  ->  SPACE  ->  "playing"  ->  (your rule)  ->  "game_over"  ->  SPACE  ->  "playing"
"""


import pygame
import random
import math

# ==========================================
# 1. INITIAL SETUP
# ==========================================

pygame.init()

WIDTH = 900
HEIGHT = 650

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("STAR CATCHER - Advanced Edition")

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 28)
big_font = pygame.font.SysFont("Arial", 65)
small_font = pygame.font.SysFont("Arial", 20)

# Colours
BG = (12, 10, 40)
WHITE = (255, 255, 255)
GOLD = (255, 215, 0)
BLUE = (50, 180, 255)
PURPLE = (180, 80, 255)
RED = (255, 70, 70)
GREEN = (80, 255, 150)

PLAYER_SPEED = 7

# Game settings
STARTING_LIVES = 5


# ==========================================
# 2. STAR DRAWING FUNCTION
# ==========================================

def create_star_points(x, y, outer_radius, inner_radius):
    """Create the points of a five-pointed star."""

    points = []

    # TODO: generate 10 alternating inner and outer points
    for i in range(10):

        angle = math.radians(i * 36 - 90)

        if i % 2 == 0:
            radius = outer_radius
        else:
            radius = inner_radius

        px = x + math.cos(angle) * radius
        py = y + math.sin(angle) * radius

        points.append((px, py))

    return points


def draw_star(surface, color, x, y, size):
    """Draw a five-pointed star."""

    points = create_star_points(x, y, size, size * 0.45)

    pygame.draw.polygon(surface, color, points)


# ==========================================
# 3. RESET GAME
# ==========================================

def reset_game():

    global player, stars, gems
    global score, lives, particles
    global game_time

    # TODO: create player rectangle
    player = pygame.Rect(
        WIDTH // 2 - 35,
        HEIGHT - 90,
        70,
        35
    )

    # TODO: initialize empty object lists
    stars = []
    gems = []
    particles = []

    # TODO: reset score and lives
    score = 0
    lives = STARTING_LIVES

    game_time = 0


# ==========================================
# 4. DISPLAY TEXT
# ==========================================

def draw_text(text, the_font, color, x, y):

    surface = the_font.render(text, True, color)

    screen.blit(
        surface,
        surface.get_rect(center=(x, y))
    )


# ==========================================
# 5. SPAWN OBJECTS
# ==========================================

def spawn_star():

    x = random.randint(25, WIDTH - 25)

    star = {
        "rect": pygame.Rect(x - 15, -30, 30, 30),
        "speed": random.randint(2, 4)
    }

    stars.append(star)


def spawn_gem():

    x = random.randint(25, WIDTH - 25)

    gem = {
        "rect": pygame.Rect(x - 12, -25, 24, 24),
        "speed": random.randint(2, 3)
    }

    gems.append(gem)


# ==========================================
# 6. PARTICLE EFFECT
# ==========================================

def create_particles(x, y, color):

    # TODO: generate small particles
    for i in range(12):

        particle = {
            "x": x,
            "y": y,
            "dx": random.uniform(-3, 3),
            "dy": random.uniform(-3, 3),
            "life": 30,
            "color": color
        }

        particles.append(particle)


def update_particles():

    for particle in particles[:]:

        particle["x"] += particle["dx"]
        particle["y"] += particle["dy"]

        particle["life"] -= 1

        if particle["life"] <= 0:
            particles.remove(particle)


def draw_particles():

    for particle in particles:

        pygame.draw.circle(
            screen,
            particle["color"],
            (int(particle["x"]), int(particle["y"])),
            3
        )


# ==========================================
# 7. INITIAL GAME VARIABLES
# ==========================================

reset_game()

high_score = 0

state = "start"

running = True

star_spawn_timer = 0
gem_spawn_timer = 0


# ==========================================
# 8. MAIN GAME LOOP
# ==========================================

while running:

    dt = clock.tick(60)

    # ======================================
    # 8A. EVENT HANDLING
    # ======================================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # TODO: start or restart game
            if event.key == pygame.K_SPACE:

                if state in ("start", "game_over"):

                    reset_game()

                    star_spawn_timer = 0
                    gem_spawn_timer = 0

                    state = "playing"

            # TODO: pause and resume
            if event.key == pygame.K_p:

                if state == "playing":
                    state = "paused"

                elif state == "paused":
                    state = "playing"


    # ======================================
    # 8B. UPDATE GAME
    # ======================================

    if state == "playing":

        game_time += dt

        keys = pygame.key.get_pressed()

        # TODO: move player left and right
        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED

        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED

        # Keep player inside screen
        player.clamp_ip(screen.get_rect())

        # ----------------------------------
        # Increasing difficulty
        # ----------------------------------

        difficulty = min(score // 10, 5)

        # ----------------------------------
        # Spawn stars
        # ----------------------------------

        star_spawn_timer += dt

        if star_spawn_timer >= max(350, 1100 - difficulty * 120):

            spawn_star()

            star_spawn_timer = 0

        # ----------------------------------
        # Spawn bonus gems
        # ----------------------------------

        gem_spawn_timer += dt

        if gem_spawn_timer >= 5000:

            spawn_gem()

            gem_spawn_timer = 0

        # ----------------------------------
        # Move stars
        # ----------------------------------

        for star in stars:
            star["rect"].y += star["speed"] + difficulty

        # ----------------------------------
        # Move gems
        # ----------------------------------

        for gem in gems:
            gem["rect"].y += gem["speed"]

        # ----------------------------------
        # Star collision detection
        # ----------------------------------

        for star in stars[:]:

            if player.colliderect(star["rect"]):

                stars.remove(star)

                score += 1

                create_particles(
                    star["rect"].centerx,
                    star["rect"].centery,
                    GOLD
                )

            elif star["rect"].top > HEIGHT:

                stars.remove(star)

                lives -= 1

        # ----------------------------------
        # Gem collision detection
        # ----------------------------------

        for gem in gems[:]:

            if player.colliderect(gem["rect"]):

                gems.remove(gem)

                score += 5

                create_particles(
                    gem["rect"].centerx,
                    gem["rect"].centery,
                    PURPLE
                )

            elif gem["rect"].top > HEIGHT:

                gems.remove(gem)

        # ----------------------------------
        # Update particles
        # ----------------------------------

        update_particles()

        # ----------------------------------
        # High score
        # ----------------------------------

        high_score = max(high_score, score)

        # TODO: check game-over condition
        if lives <= 0:

            state = "game_over"


    # ======================================
    # 8C. DRAW BACKGROUND
    # ======================================

    screen.fill(BG)

    # ======================================
    # 9. START SCREEN
    # ======================================

    if state == "start":

        draw_text(
            "STAR CATCHER",
            big_font,
            GOLD,
            WIDTH // 2,
            200
        )

        draw_text(
            "Catch falling stars and bonus gems!",
            font,
            WHITE,
            WIDTH // 2,
            290
        )

        draw_text(
            "Arrow Keys - Move",
            font,
            BLUE,
            WIDTH // 2,
            350
        )

        draw_text(
            "P - Pause",
            font,
            WHITE,
            WIDTH // 2,
            395
        )

        draw_text(
            "SPACE - Start Game",
            font,
            GREEN,
            WIDTH // 2,
            460
        )


    # ======================================
    # 10. PLAYING SCREEN
    # ======================================

    elif state == "playing":

        # TODO: draw player
        pygame.draw.rect(
            screen,
            GOLD,
            player.inflate(8, 8),
            border_radius=12
        )

        pygame.draw.rect(
            screen,
            BLUE,
            player,
            border_radius=10
        )

        # ----------------------------------
        # Draw falling stars
        # ----------------------------------

        for star in stars:

            draw_star(
                screen,
                GOLD,
                star["rect"].centerx,
                star["rect"].centery,
                17
            )

        # ----------------------------------
        # Draw bonus gems
        # ----------------------------------

        for gem in gems:

            pygame.draw.polygon(
                screen,
                PURPLE,
                [
                    (gem["rect"].centerx, gem["rect"].top),
                    (gem["rect"].right, gem["rect"].centery),
                    (gem["rect"].centerx, gem["rect"].bottom),
                    (gem["rect"].left, gem["rect"].centery)
                ]
            )

        # ----------------------------------
        # Draw particles
        # ----------------------------------

        draw_particles()

        # ----------------------------------
        # Display score and lives
        # ----------------------------------

        screen.blit(
            font.render(f"Score: {score}", True, WHITE),
            (15, 15)
        )

        screen.blit(
            font.render(f"Lives: {lives}", True, WHITE),
            (15, 55)
        )

        screen.blit(
            font.render(f"High Score: {high_score}", True, GOLD),
            (15, 95)
        )

        screen.blit(
            small_font.render("P = Pause", True, WHITE),
            (WIDTH - 120, 20)
        )


    # ======================================
    # 11. PAUSE SCREEN
    # ======================================

    elif state == "paused":

        draw_text(
            "PAUSED",
            big_font,
            GOLD,
            WIDTH // 2,
            260
        )

        draw_text(
            "Press P to continue",
            font,
            WHITE,
            WIDTH // 2,
            340
        )


    # ======================================
    # 12. GAME OVER SCREEN
    # ======================================

    elif state == "game_over":

        draw_text(
            "GAME OVER",
            big_font,
            RED,
            WIDTH // 2,
            220
        )

        draw_text(
            f"Final Score: {score}",
            font,
            WHITE,
            WIDTH // 2,
            310
        )

        draw_text(
            f"High Score: {high_score}",
            font,
            GOLD,
            WIDTH // 2,
            360
        )

        draw_text(
            "Press SPACE to play again",
            font,
            GREEN,
            WIDTH // 2,
            430
        )


    # ======================================
    # 13. UPDATE DISPLAY
    # ======================================

    pygame.display.flip()


# ==========================================
# 14. QUIT GAME
# ==========================================

pygame.quit()
