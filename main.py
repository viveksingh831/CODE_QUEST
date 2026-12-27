from http import server

import pygame
import math
import sys

# Initialize Pygame
pygame.init()

# Window Settings
WIDTH = 1200
HEIGHT = 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("CODE QUEST - Save the Campus")

clock = pygame.time.Clock()

# Colors
BG = (12, 15, 35)
WHITE = (255, 255, 255)
CYAN = (0, 220, 255)
BLUE = (35, 90, 160)

# Fonts
title_font = pygame.font.Font(None, 100)
button_font = pygame.font.Font(None, 45)
small_font = pygame.font.Font(None, 35)

# Center Position
CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT // 2

# Player Settings
player = pygame.Rect(0, 0, 50, 50)
player.center = (CENTER_X, CENTER_Y)
player_speed = 6
direction = "down"
obstacles = [
    pygame.Rect(100, 100, 300, 180),  # College
    pygame.Rect(800, 100, 300, 180),  # Library
    pygame.Rect(100, 520, 300, 180),  # Lab
    pygame.Rect(800, 520, 300, 180),  # Server Room
]
tree_positions = [
    (450, 150), (700, 150),
    (450, 650), (700, 650),
    (50, 300), (1150, 300),
    (50, 500), (1150, 500)
]

for x, y in tree_positions:
    obstacles.append(pygame.Rect(x - 25, y - 25, 50, 50))

# Page Settings
page = "menu"
running = True


# Draw Text
def draw_text(text, font, color, x, y):
    image = font.render(text, True, color)
    rect = image.get_rect(center=(x, y))
    screen.blit(image, rect)


# Draw Button
def draw_button(text, y, width=350, height=75):

    x = CENTER_X - width // 2
    rect = pygame.Rect(x, y, width, height)

    mouse_pos = pygame.mouse.get_pos()

    if rect.collidepoint(mouse_pos):
        color = CYAN
    else:
        color = BLUE

    pygame.draw.rect(screen, color, rect, border_radius=15)
    pygame.draw.rect(screen, WHITE, rect, 2, border_radius=15)

    draw_text(
        text,
        button_font,
        WHITE,
        CENTER_X,
        y + height // 2
    )

    return rect

def draw_player(rect, direction, moving):

    # Animation frames
    frame = (pygame.time.get_ticks() // 120) % 2

    x, y = rect.center

    # Walking movement
    if moving:
        leg_offset = 5 if frame == 0 else -5
    else:
        leg_offset = 0

    # Backpack
    pygame.draw.rect(
        screen, (120, 65, 30),
        (x - 18, y - 5, 36, 28),
        border_radius=7
    )

    # Body
    pygame.draw.rect(
        screen, (30, 100, 220),
        (x - 13, y - 10, 26, 27),
        border_radius=6
    )

    # Legs
    pygame.draw.line(
        screen, (35, 35, 45),
        (x - 7, y + 16),
        (x - 7 + leg_offset, y + 24),
        6
    )

    pygame.draw.line(
        screen, (35, 35, 45),
        (x + 7, y + 16),
        (x + 7 - leg_offset, y + 24),
        6
    )

    # Head
    pygame.draw.circle(
        screen, (255, 190, 130),
        (x, y - 17), 11
    )

    # Direction indicators (eyes)
    if direction == "down":
        eye_y = y - 15
        pygame.draw.circle(screen, (20, 20, 20), (x - 4, eye_y), 2)
        pygame.draw.circle(screen, (20, 20, 20), (x + 4, eye_y), 2)

    elif direction == "up":
        pygame.draw.arc(
            screen, (60, 35, 20),
            (x - 10, y - 28, 20, 14),
            0, 3.14, 4
        )

    elif direction == "left":
        pygame.draw.circle(
            screen, (20, 20, 20),
            (x - 7, y - 17), 2
        )

    elif direction == "right":
        pygame.draw.circle(
            screen, (20, 20, 20),
            (x + 7, y - 17), 2
        )

# Stylish Data Chip
def draw_data_chip(chip):

            center_x, center_y = chip.center

            # Pulse animation
            pulse = math.sin(pygame.time.get_ticks() / 250) * 3
            radius = 15 + pulse

            # Glow
            glow = pygame.Surface((60, 60), pygame.SRCALPHA)

            pygame.draw.circle(glow, (0, 220, 255, 35), (30, 30), 25)
            pygame.draw.circle(glow, (0, 220, 255, 65), (30, 30), 18)
            pygame.draw.circle(glow, (0, 220, 255, 100), (30, 30), 12)

            screen.blit(glow, (center_x - 30, center_y - 30))

            # Diamond shape
            points = [
             (center_x, center_y - radius),
             (center_x + radius, center_y),
             (center_x, center_y + radius),
             (center_x - radius, center_y)
            ]

            pygame.draw.polygon(screen, CYAN, points)
            pygame.draw.polygon(screen, WHITE, points, 2)

            # Inner crystal
            inner_points = [
              (center_x, center_y - radius * 0.55),
              (center_x + radius * 0.55, center_y),
              (center_x, center_y + radius * 0.55),
              (center_x - radius * 0.55, center_y)
            ]

            pygame.draw.polygon(screen, WHITE, inner_points)


# Draw Campus
def draw_campus():
    # Grass background
    screen.fill((65, 135, 75))

    # Main roads
    pygame.draw.rect(screen, (100, 100, 100), (0, 350, WIDTH, 100))
    pygame.draw.rect(screen, (100, 100, 100), (550, 0, 100, HEIGHT))

    # Road markings
    for x in range(0, WIDTH, 100):
        pygame.draw.rect(screen, WHITE, (x, 395, 50, 5))

    for y in range(0, HEIGHT, 100):
        pygame.draw.rect(screen, WHITE, (595, y, 5, 50))

    # Buildings
    pygame.draw.rect(screen, (180, 160, 130), (100, 100, 300, 180))
    pygame.draw.rect(screen, (180, 160, 130), (800, 100, 300, 180))
    pygame.draw.rect(screen, (180, 160, 130), (100, 520, 300, 180))
    pygame.draw.rect(screen, (180, 160, 130), (800, 520, 300, 180))

    # Building borders
    pygame.draw.rect(screen, (50, 50, 50), (100, 100, 300, 180), 5)
    pygame.draw.rect(screen, (50, 50, 50), (800, 100, 300, 180), 5)
    pygame.draw.rect(screen, (50, 50, 50), (100, 520, 300, 180), 5)
    pygame.draw.rect(screen, (50, 50, 50), (800, 520, 300, 180), 5)

    # Building names
    draw_text("COLLEGE", small_font, WHITE, 250, 190)
    draw_text("LIBRARY", small_font, WHITE, 950, 190)
    draw_text("LAB", small_font, WHITE, 250, 610)
    draw_text("SERVER ROOM", small_font, WHITE, 950, 610)

    # Trees
    tree_positions = [
        (450, 150), (700, 150),
        (450, 650), (700, 650),
        (50, 300), (1150, 300),
        (50, 500), (1150, 500)
    ]

    for x, y in tree_positions:
        pygame.draw.circle(screen, (30, 90, 35), (x, y), 25)
        pygame.draw.circle(screen, (40, 160, 50), (x, y), 18) 
# Data Chips
chips = [
    pygame.Rect(500, 300, 30, 30),
    pygame.Rect(700, 300, 30, 30),
    pygame.Rect(500, 500, 30, 30),
    pygame.Rect(700, 500, 30, 30)
]

chips_collected = 0      
server_unlocked = False

# Server Room Door
server_door = pygame.Rect(800, 520, 300, 180)
# Network Puzzle
puzzle_step = 0
puzzle_solved = False

# Network Puzzle Button
node1_rect = pygame.Rect(350,450,120,70)
node2_rect = pygame.Rect(540,450,120,70)
node3_rect = pygame.Rect(730,450,120,70)

node_font = pygame.font.Font(None,32)

server3_online = False

# Next_level Button
next_level_rect = pygame.Rect(500, 600, 200, 60)

# LEVEL 2 CAMPUS MAP
def draw_level2_campus():

    # Grass Background
    screen.fill((45, 110, 65))

    # Roads
    pygame.draw.rect(screen, (85, 85, 95), (0, 350, WIDTH, 100))
    pygame.draw.rect(screen, (85, 85, 95), (550, 0, 100, HEIGHT))

    # Road Markings
    for x in range(0, WIDTH, 100):
        pygame.draw.rect(screen, WHITE, (x, 395, 50, 5))

    for y in range(0, HEIGHT, 100):
        pygame.draw.rect(screen, WHITE, (595, y, 5, 50))

    # Buildings
    buildings = [
        (100, 100, 300, 180),
        (800, 100, 300, 180),
        (100, 520, 300, 180),
        (800, 520, 300, 180)
    ]

    for building in buildings:
        pygame.draw.rect(screen, (45, 65, 100), building)
        pygame.draw.rect(screen, CYAN, building, 4)

    # Building Names
    draw_text("RESEARCH CENTER", small_font, WHITE, 250, 190)
    draw_text("DATA CENTER", small_font, WHITE, 950, 190)
    draw_text("ROBOTICS LAB", small_font, WHITE, 250, 610)
    draw_text("CONTROL ROOM", small_font, WHITE, 950, 610)

    # Trees
    trees = [
        (450, 150), (700, 150),
        (450, 650), (700, 650),
        (50, 300), (1150, 300)
    ]

    for x, y in trees:
        pygame.draw.circle(screen, (25, 75, 30), (x, y), 25)
        pygame.draw.circle(screen, (40, 150, 55), (x, y), 18)


def draw_maze():

    screen.fill((15, 20, 35))

    for row_index, row in enumerate(maze):
        for col_index, cell in enumerate(row):

            x = maze_x + col_index * maze_cell_size
            y = maze_y + row_index * maze_cell_size

            if cell == "1":
                pygame.draw.rect(
                    screen,
                    (40, 120, 180),
                    (x, y, maze_cell_size, maze_cell_size)
                )

                pygame.draw.rect(
                    screen,
                    (10, 30, 60),
                    (x, y, maze_cell_size, maze_cell_size),
                    2
                )

    # GREEN EXIT
    pygame.draw.rect(screen, (0, 220, 100), maze_exit)

    # YELLOW PLAYER
    pygame.draw.rect(screen, (255, 220, 0), maze_player)

    # STAGE COMPLETED MESSAGE
    if maze_stage_completed:

        complete_font = pygame.font.SysFont(None, 70)

        message = complete_font.render(
            "STAGE 1 COMPLETED!",
            True,
            (0, 255, 100)
        )

        screen.blit(message, (350, 50))



   

# LEVEL 2 - STAGE 1: MAZE ESCAPE

maze = [
    "1111111111111111",
    "1000000010000001",
    "1011111010111101",
    "1010000010000101",
    "1010111111100101",
    "1000100000000101",
    "1110101110111101",
    "1000001000000001",
    "1011101011110101",
    "1000100000010001",
    "1011111111011101",
    "1111111111111111"
]

maze_cell_size = 50
maze_x = 200
maze_y = 100

maze_player = pygame.Rect(250, 150, 35, 35)
maze_player_speed = 5
# MAZE EXIT
maze_exit = pygame.Rect(
    maze_x + 14 * maze_cell_size,
    maze_y + 9 * maze_cell_size,
    maze_cell_size,
    maze_cell_size
)

# STAGE COMPLETION
maze_stage_completed = False
# STAGE COMPLETION
maze_stage_completed = False

# STAGE 2 VARIABLES

arena_rect = pygame.Rect(80, 220, 1040, 450)

robot_player = pygame.Rect(100, 350, 40, 40)

robots = [
    {
        "rect": pygame.Rect(350, 290, 60, 60),
        "speed": 4,
        "direction": 1,
        "min_x": 160,
        "max_x": 1050
    },
    {
        "rect": pygame.Rect(750, 430, 60, 60),
        "speed": 5,
        "direction": -1,
        "min_x": 160,
        "max_x": 1050
    },
    {
        "rect": pygame.Rect(450, 560, 60, 60),
        "speed": 3,
        "direction": 1,
        "min_x": 160,
        "max_x": 1050
    }
]

robot_exit = pygame.Rect(1050, 350, 50, 80)

stage2_completed = False

def check_maze_collision(rect):

    for row_index, row in enumerate(maze):
        for col_index, cell in enumerate(row):

            if cell == "1":

                wall_rect = pygame.Rect(
                    maze_x + col_index * maze_cell_size,
                    maze_y + row_index * maze_cell_size,
                    maze_cell_size,
                    maze_cell_size
                )

                if rect.colliderect(wall_rect):
                    return True

    return False





# Main Game Loop
while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # KEYBOARD EVENTS
        if event.type == pygame.KEYDOWN:

            # ESC KEY
            if event.key == pygame.K_ESCAPE:
                if page == "menu":
                    running = False
                else:
                    page = "menu"

            # SERVER DOOR INTERACTION
            if page == "game" and event.key == pygame.K_e:

                if player.colliderect(server_door.inflate(80, 80)):
                    if server_unlocked:
                        page = "server_room"

        # MOUSE EVENTS
        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                mouse_pos = event.pos

                # MENU PAGE
                if page == "menu":

                    if start_rect.collidepoint(mouse_pos):

                        player.center = (CENTER_X, CENTER_Y)
                        direction = "down"

                        chips = [
                            pygame.Rect(500, 300, 30, 30),
                            pygame.Rect(700, 300, 30, 30),
                            pygame.Rect(500, 500, 30, 30),
                            pygame.Rect(700, 500, 30, 30)
                        ]

                        chips_collected = 0
                        server_unlocked = False
                        page = "game"

                    elif instruction_rect.collidepoint(mouse_pos):
                        page = "instructions"

                    elif exit_rect.collidepoint(mouse_pos):
                        running = False

                # GAME PAGE
                elif page == "game":

                    if back_rect.collidepoint(mouse_pos):
                        page = "menu"

                # REPAIR PUZZLE PAGE
                elif page == "repair_puzzle":

                    if back_rect.collidepoint(mouse_pos):
                        page = "server_room"

                    elif puzzle_solved and next_level_rect.collidepoint(mouse_pos):
                        page = "level2"

                    elif node1_rect.collidepoint(mouse_pos):
                        if puzzle_step == 0:
                            puzzle_step = 1
                        else:
                            puzzle_step = 0

                    elif node2_rect.collidepoint(mouse_pos):
                        if puzzle_step == 1:
                            puzzle_step = 2
                        else:
                            puzzle_step = 0

                    elif node3_rect.collidepoint(mouse_pos):
                        if puzzle_step == 2:
                            puzzle_step = 3
                            puzzle_solved = True
                            server3_online = True
                        else:
                            puzzle_step = 0

                # INSTRUCTIONS PAGE
                elif page == "instructions":

                    if back_rect.collidepoint(mouse_pos):
                        page = "menu"

                # LEVEL 2 INTRO
                elif page == "level2":

                    if level2_start_rect.collidepoint(mouse_pos):
                        page = "level2_game"

                    elif main_menu_rect.collidepoint(mouse_pos):
                        page = "menu"

                # LEVEL 2 MAZE
                elif page == "level2_game":

                    if maze_stage_completed and next_stage_rect.collidepoint(mouse_pos):
                        page = "stage2"

                    elif level2_back_rect.collidepoint(mouse_pos):
                        page = "level2"

                # STAGE 2 INTRO
                elif page == "stage2":

                    if stage2_start_rect.collidepoint(mouse_pos):
                        page = "stage2_game"

                    elif stage2_back_rect.collidepoint(mouse_pos):
                        page = "level2_game"
                    elif page == "stage2_game":

                          if stage2_game_back_rect.collidepoint(mouse_pos):
                             page = "stage2"
                elif page == "game_completed":

                     if final_menu_rect.collidepoint(mouse_pos):
                         page = "menu"

                     elif play_again_rect.collidepoint(mouse_pos):

                          stage2_completed = False
                          maze_stage_completed = False

                          robot_player.x = 100
                          robot_player.y = 350

                          page = "menu"

                # SERVER ROOM
                elif page == "server_room":

                    if back_rect.collidepoint(mouse_pos):
                        page = "game"

                    elif server3_rect.collidepoint(mouse_pos):
                        page = "repair_puzzle"

    # LEVEL 2 MAZE MOVEMENT
    if page == "level2_game" and not maze_stage_completed:

        keys = pygame.key.get_pressed()

        dx = 0
        dy = 0

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx = -maze_player_speed

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx = maze_player_speed

        if keys[pygame.K_UP] or keys[pygame.K_w]:
            dy = -maze_player_speed

        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            dy = maze_player_speed

        test_rect = maze_player.copy()
        test_rect.x += dx

        if not check_maze_collision(test_rect):
            maze_player.x += dx

        test_rect = maze_player.copy()
        test_rect.y += dy

        if not check_maze_collision(test_rect):
            maze_player.y += dy

        # CHECK MAZE EXIT
        if maze_player.colliderect(maze_exit):
            maze_stage_completed = True

    # STAGE 2 ROBOT MOVEMENT
    if page == "stage2_game" and not stage2_completed:

         keys = pygame.key.get_pressed()

         if keys[pygame.K_LEFT] or keys[pygame.K_a]:
             robot_player.x -= 5

         if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
             robot_player.x += 5

         if keys[pygame.K_UP] or keys[pygame.K_w]:
             robot_player.y -= 5

         if keys[pygame.K_DOWN] or keys[pygame.K_s]:
             robot_player.y += 5

         # PLAYER ARENA BOUNDARY
         robot_player.clamp_ip(arena_rect)

         # MOVE ALL ROBOTS
         for bot in robots:

             bot["rect"].x += bot["speed"] * bot["direction"]

             if bot["rect"].left <= bot["min_x"]:
                 bot["direction"] = 1

             if bot["rect"].right >= bot["max_x"]:
                 bot["direction"] = -1

             # PLAYER COLLISION
             if robot_player.colliderect(bot["rect"]):
                 robot_player.x = 100
                 robot_player.y = 350

         # REACH EXIT
         if robot_player.colliderect(robot_exit):
             stage2_completed = True
             page = "game_completed"

   

   

                
    # Background
    screen.fill(BG)

    # MAIN MENU
    if page == "menu":

        draw_text(
            "CODE QUEST",
            title_font,
            CYAN,
            CENTER_X,
            180
        )

        draw_text(
            "SAVE THE CAMPUS",
            small_font,
            WHITE,
            CENTER_X,
            260
        )

        start_rect = draw_button("START GAME", 350)
        instruction_rect = draw_button("INSTRUCTIONS", 455)
        exit_rect = draw_button("EXIT GAME", 560)

    # GAME PAGE
    elif page == "game":
        draw_campus()
        # Draw Server Room Door

        # Door frame
        pygame.draw.rect(screen, (40, 40, 50), server_door.inflate(8, 8))

        # Door panel
        if server_unlocked:
           door_color = (0, 200, 120)
        else:
            door_color = (150, 50, 50)

        pygame.draw.rect(screen, door_color, server_door)

        # Door border
        pygame.draw.rect(screen, WHITE, server_door, 3)

        # Door handle
        pygame.draw.circle(
        screen,
        (255, 220, 50),
        (server_door.right - 10, server_door.centery),
          5
        )
        # Door Message
        if player.colliderect(server_door.inflate(80, 80)):

           if server_unlocked:
               draw_text(
                   "PRESS E TO ENTER",
                  room_font,
                  CYAN,
                  950,
                  650
                )
           else:
             draw_text(
                "COLLECT ALL 4 DATA CHIPS!",
               small_font,
               WHITE,
               CENTER_X,
               300
            )
             
        draw_text(
            "CAMPUS MISSION",
            title_font,
            CYAN,
            CENTER_X,
            40
        )

        
        # Player Movement
        keys = pygame.key.get_pressed()
        moving = False

        # Horizontal movement
        old_x = player.x

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
           player.x -= player_speed
           direction = "left"
           moving = True

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
           player.x += player_speed
           direction = "right"
           moving = True

        # Collision check (Horizontal)
        for obstacle in obstacles:
           if player.colliderect(obstacle):
               player.x = old_x

        # Vertical movement
        old_y = player.y

        if keys[pygame.K_w] or keys[pygame.K_UP]:
           player.y -= player_speed
           direction = "up"
           moving = True

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
           player.y += player_speed
           direction = "down"
           moving = True

        # Collision check (Vertical)
        for obstacle in obstacles:
           if player.colliderect(obstacle):
               player.y = old_y

        # Screen boundary
        player.clamp_ip(screen.get_rect())

        # Draw Player
        draw_player(player, direction, moving)

        #Collect Data Chips
        for chip in chips[:]:
            if player.colliderect(chip):
                chips.remove(chip)
                chips_collected +=1
                if chips_collected==4:
                    server_unlocked = True


        #Server Room Massages
        room_font = pygame.font.Font(None,28)
        # Chip counter
        draw_text(
            f"DATA CHIPS: {chips_collected}/4",
            room_font,
            WHITE,
            950,
            550
        
        )
        if server_unlocked:
            draw_text(
                "SERVER ROOM UNLOCKED!",
                room_font,
                CYAN,
                950,
                600
            )
        else:
            draw_text(
                "SERVER ROOM LOCKED",
                room_font,
                WHITE,
                950,
                600
            )

        # Draw Data Chips
        for chip in chips:
            draw_data_chip(chip)

        
    # SERVER ROOM PAGE
    elif page == "server_room":

       # Background
       screen.fill((12, 18, 32))

       # Main Wall
       pygame.draw.rect(
          screen,
          (25, 38, 58),
          (80, 100, 1040, 560)
        )

        # Floor
       pygame.draw.rect(
           screen,
           (35, 45, 58),
           (80, 560, 1040, 180)
        )

        # Floor Lines
       for x in range(100, 1120, 80):
           pygame.draw.line(
               screen,
               (55, 70, 85),
               (x, 560),
               (x, 740),
                2
            )

       for y in range(590, 740, 40):
           pygame.draw.line(
              screen,
              (55, 70, 85),
              (80, y),
              (1120, y),
               2
            )

        # Room Title
       draw_text(
           "SERVER ROOM - LEVEL 1",
          title_font,
          CYAN,
          CENTER_X,
          65
        )

       draw_text(
          "NETWORK CONTROL CENTER",
          small_font,
          WHITE,
          CENTER_X,
          115
        )

        # Server 3 Interaction Area
       server3_rect = pygame.Rect(830, 220, 150, 300)

       
        # Server Rack Positions
       rack_positions = [220, 525, 830]
        
       for i, rack_x in enumerate(rack_positions):
        
            rack = pygame.Rect(rack_x, 220, 150, 300)
        
            # Rack Shadow
            pygame.draw.rect(
                screen,
                (5, 8, 15),
                rack.move(8, 8)
            )
        
            # Rack Body
            pygame.draw.rect(
                screen,
                (30, 40, 55),
                rack
            )
        
            # Rack Border
            pygame.draw.rect(
                screen,
                CYAN,
                rack,
                3
            )
        
            # Rack Inner Panel
            pygame.draw.rect(
                screen,
                (12, 20, 32),
                (rack_x + 10, 230, 130, 280)
            )
        
            # Server Units
            for row in range(5):
        
                unit_y = 245 + row * 50
        
                pygame.draw.rect(
                    screen,
                    (45, 60, 80),
                    (rack_x + 18, unit_y, 114, 38)
                )
        
                pygame.draw.rect(
                    screen,
                    (80, 100, 125),
                    (rack_x + 18, unit_y, 114, 38),
                    1
                )
        
                # Server LED
                if i < 2 or server3_online:
                    led_color = (0, 255, 120)
                else:
                    led_color = (255, 60, 60)
        
                pygame.draw.circle(
                    screen,
                    led_color,
                    (rack_x + 112, unit_y + 12),
                    4
                )
        
                pygame.draw.circle(
                    screen,
                    CYAN,
                    (rack_x + 112, unit_y + 25),
                    3
                )
        
            # Rack Label
            draw_text(
                f"SERVER {i + 1}",
                small_font,
                WHITE,
                rack.centerx,
                540
            )
        
            # Status
            if i < 2:
                status = "ONLINE"
                status_color = (0, 255, 120)
            elif server3_online:
                status = "ONLINE"
                status_color = (0, 255, 120)
            else:
                status = "OFFLINE"
                status_color = (255,70,70)
        
            draw_text(
                status,
                small_font,
                status_color,
                rack.centerx,
                575
            )
        
        # Back Button
       back_rect = draw_button("BACK", 710, 250, 65)

    # Repair Puzzle Page
    elif page == "repair_puzzle":
        # Background
        screen.fill((12,18,32))
    
        # Main Panel
        pygame.draw.rect(
             screen,
             (25,38,58),
             (150,150,900,500),
              border_radius=20
            )
    
        pygame.draw.rect(
             screen,
             CYAN,
             (150,150,900,500),
              3,
              border_radius=20
            )
    
        # Title
        
        draw_text(
             "NETWORK REPAIR",
              title_font,
              CYAN,
              CENTER_X,
              210
            )
    
        # Mission
        if not server3_online:
              draw_text(
             "SERVER 3 IS OFFLINE",
              small_font,
              (255,80,80),
              CENTER_X,
              300
            )
    
        draw_text(
             "Reconnect the network to restore the server",
              small_font,
              WHITE,
              CENTER_X,
              370
            )
    
        # PUZZLE AREA
        pygame.draw.rect(
             screen,
             (15,25,40),
             (350,420,500,120),
              border_radius=10
            )
    
        
    
        # Back Button
        back_rect = draw_button("Back",730,250,60)
    
        # Node Colors
        node1_color = (0, 180, 100) if puzzle_step >= 1 else (40, 70, 100)
        node2_color = (0, 180, 100) if puzzle_step >= 2 else (40, 70, 100)
        node3_color = (0, 180, 100) if puzzle_step >= 3 else (40, 70, 100)

        pygame.draw.rect(screen, node1_color, node1_rect, border_radius=10)
        pygame.draw.rect(screen, node2_color, node2_rect, border_radius=10)
        pygame.draw.rect(screen, node3_color, node3_rect, border_radius=10)
        pygame.draw.rect(screen, (0, 220, 255), node1_rect, 3, border_radius=10)
        pygame.draw.rect(screen, (0, 220, 255), node2_rect, 3, border_radius=10)
        pygame.draw.rect(screen, (0, 220, 255), node3_rect, 3, border_radius=10)

        node_text1 = node_font.render("NODE 1", True, WHITE)
        node_text2 = node_font.render("NODE 2", True, WHITE)
        node_text3 = node_font.render("NODE 3", True, WHITE)

        screen.blit(node_text1, node_text1.get_rect(center=node1_rect.center))
        screen.blit(node_text2, node_text2.get_rect(center=node2_rect.center))
        screen.blit(node_text3, node_text3.get_rect(center=node3_rect.center))

        # Puzzle Success Message
        if puzzle_solved:
               draw_text(
               "NETWORK RESTORED SUCCESSFULLY!",
                node_font,
                (0, 255, 120),
                CENTER_X,
                570
            )
            
            # Next Level Button
               next_level_rect = draw_button("NEXT LEVEL", 650, 350, 75)

    # Level 2 Page
    # LEVEL 2 PAGE
    elif page == "level2":
        screen.fill((12, 18, 32))
        draw_text(
               "LEVEL 2 - NEW MISSION",
                title_font,
                CYAN,
                CENTER_X,
                150
            )

        draw_text(
               "LEVEL 1 COMPLETED SUCCESSFULLY!",
                small_font,
                (0, 255, 120),
                CENTER_X,
                250
           )

        draw_text(
                "GET READY FOR YOUR NEXT CHALLENGE",
                small_font,
                WHITE,
                CENTER_X,
                330
            )

        level2_start_rect = draw_button("START LEVEL 2 ", 430, 350, 75)
        main_menu_rect = draw_button("MAIN MENU", 540, 300, 65)

    # LEVEL 2 GAMEPLAY
    elif page == "level2_game":
          draw_maze()

          level2_back_rect = draw_button("BACK", 710, 250, 65)

          if maze_stage_completed:
              next_stage_rect = draw_button("NEXT STAGE", 620, 300, 70)
    # STAGE 2 PAGE
    elif page == "stage2":

         screen.fill((12, 18, 32))

         draw_text(
               "STAGE 2 - ROBOT PATROL",
                title_font,
                CYAN,
                CENTER_X,
                180
            )

         draw_text(
              "AVOID THE ROBOT AND REACH THE EXIT!",
               small_font,
               WHITE,
               CENTER_X,
               300
            )

         stage2_start_rect = draw_button(
              "START STAGE 2", 430, 350, 75
            )

         stage2_back_rect = draw_button(
              "BACK", 540, 250, 65
           )
        
    # STAGE 2 GAMEPLAY

    elif page == "stage2_game":

         screen.fill((12, 18, 32))

         draw_text(
             "ROBOT PATROL",
              title_font,
              CYAN,
              CENTER_X,
              70
            )

         draw_text(
             "AVOID THE ROBOTS AND REACH THE EXIT",
              small_font,
              WHITE,
              CENTER_X,
              140
            )

        # GAME ARENA
         pygame.draw.rect(
         screen,
         (35, 45, 65),
         arena_rect,
         border_radius=15
        )

        # EXIT
         pygame.draw.rect(
         screen,
         (0, 200, 100),
         robot_exit,
         border_radius=8
        )

         draw_text(
         "EXIT",
         small_font,
         WHITE,
         robot_exit.centerx,
         robot_exit.centery
        )

        # DRAW ALL ROBOTS
         for index, bot in enumerate(robots):

             pygame.draw.rect(
             screen,
             (220, 50, 50),
             bot["rect"],
             border_radius=12
            )

             draw_text(
             "BOT " + str(index + 1),
             small_font,
             WHITE,
             bot["rect"].centerx,
             bot["rect"].centery
            )

        # PLAYER
         pygame.draw.rect(
         screen,
         (255, 220, 0),
         robot_player,
         border_radius=8
        )

         draw_text(
         "WASD / ARROW KEYS - MOVE",
         small_font,
         CYAN,
         CENTER_X,
         710
        )

        # BACK BUTTON
         stage2_game_back_rect = draw_button(
         "BACK",
         1030,
         80,
         65
        )

         if stage2_completed:

             draw_text(
             "STAGE 2 COMPLETED!",
             title_font,
             (0, 255, 100),
             CENTER_X,
             500
            )

        # FINAL GAME COMPLETED PAGE

    elif page == "game_completed":

        screen.fill((12, 18, 32))

        draw_text(
            "CONGRATULATIONS!",
            title_font, (0, 255, 100),
            CENTER_X, 180
        )

        draw_text(
            "GAME COMPLETED SUCCESSFULLY!",
            small_font, CYAN,
            CENTER_X, 280
        )

        draw_text(
            "You have successfully saved the campus.",
            small_font, WHITE,
            CENTER_X, 350
        )

        play_again_rect = draw_button(
            "PLAY AGAIN", 430, 350, 75
        )

        final_menu_rect = draw_button(
            "MAIN MENU", 540, 350, 75
        )
    # INSTRUCTIONS PAGE
    elif page == "instructions":

        draw_text(
            "HOW TO PLAY",
            title_font,
            CYAN,
            CENTER_X,
            160
        )

        draw_text("W A S D - Move Player", small_font, WHITE, CENTER_X, 300)
        draw_text("ARROW KEYS - Move Player", small_font, WHITE, CENTER_X, 370)
        draw_text("SPACE - Action", small_font, WHITE, CENTER_X, 440)
        draw_text("E - Interact", small_font, WHITE, CENTER_X, 510)

        back_rect = draw_button("BACK", 620, 250, 65)

    # Update Display
    pygame.display.update()

    clock.tick(60)


# Quit Pygame
pygame.quit()
sys.exit()