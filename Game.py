import pygame, sys, random

def ball_movement():
    """
    Handles the movement of the ball and collision detection with the player and screen boundaries.
    """
    global ball_speed_x, ball_speed_y, score, ball_color, start, high_score, player_lives

    # Move the ball
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # Start the ball movement when the game begins
    if start:
        ball_color = cyan # (NEW) Makes ball's color cyan by default
        if high_score < score:
            high_score = score # (NEW) Creates the high score
        ball_speed_x = 3 * random.choice((1, -1))  # Randomize initial horizontal direction
        ball_speed_y = 7 * random.choice((1, -1))  # Randomize initial vertical direction
        start = False

    # Ball collision with the player paddle
    if ball.colliderect(player):
        if abs(ball.bottom - player.top) < 10:  # Check if ball hits the top of the paddle
            # TODO Task 2: Fix score to increase by 1
            score += 1 # Increase player score
            if high_score < score:
                high_score = score # (NEW) Edits the high_score's value
            ball_speed_y *= -1  # Reverse ball's vertical direction
            ball_speed_x *= 1.2   # Increase the ball's speed
            # (NEW) Randomizes ball's color
            ball_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            # TODO Task 3: Increase the ball's speed by x

    # Ball collision with top boundary
    if ball.top <= 0:
        ball_speed_y *= -1  # Reverse ball's vertical direction

    # Ball collision with left and right boundaries
    if ball.left <= 0 or ball.right >= screen_width:
        ball_speed_x *= -1

    # Ball goes below the bottom boundary (missed by player)
    if ball.bottom > screen_height:
        player_lives -= 1 # (NEW) Subtracts a life
        restart()  # Reset the game

def player_movement():
    """
    Handles the movement of the player paddle, keeping it within the screen boundaries.
    """
    player.x += player_speed  # Move the player paddle horizontally

    # Prevent the paddle from moving out of the screen boundaries
    if player.left <= 0:
        player.left = 0
    if player.right >= screen_width:
        player.right = screen_width

def restart():
    """
    Resets the ball and player scores to the initial state.
    """
    global ball_speed_x, ball_speed_y, score, ball_color, start
    if player_lives > 0:
        ball.center = (screen_width / 2, screen_height / 2)  # Reset ball position to center
        ball_speed_y, ball_speed_x = 0, 0  # Stop ball movement
        ball_color = cyan  # resets ball color to cyan
        start = False
    else:
        game_over()

def game_over():
    '''
    (NEW) Resets the player's lives, score, and the ball to their initial state.
    '''
    global player_lives, score, start

    screen.fill(red) # (NEW) Covers the screen
    # (NEW) Displays Game Over
    game_over_text = basic_font.render("Game Over", False, (0,0,0))
    screen.blit(game_over_text, (screen_width/2 - 60, screen_height/2))

    # (NEW) Updates display
    pygame.display.flip()
    pygame.time.wait(2000)

    # (NEW) Resets variables
    player_lives = 3
    score = 0
    start = False

    restart()


# General setup
pygame.mixer.pre_init(44100, -16, 1, 1024)
pygame.init()
clock = pygame.time.Clock()

# Main Window setup
screen_width = 500  # Screen width (can be adjusted)
screen_height = 500  # Screen height (can be adjusted)
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Pong')  # Set window title

# Colors
red = (255,105,97)
black = (0, 0, 0)
cyan = (0,200,200)
cream = (255,253,208)
dark_blue = (0,0, 100)
score_color = (95,0,160)
high_score_color = (162,25,255)
bg_color = pygame.Color(cream)

# Game Rectangles (ball and player paddle)
ball = pygame.Rect(screen_width / 2 - 15, screen_height / 2 - 15, 30, 30)  # Ball (centered)
player = pygame.Rect(screen_width/2 - 45, screen_height - 20, 100, 15)  # Player paddle

# Game Variables
ball_speed_x = 0
ball_speed_y = 0
player_speed = 0
player_lives = 3

ball_color = cyan

# Score and High Score Text setup
score = 0
basic_font = pygame.font.Font('freesansbold.ttf', 25)  # Font for displaying score
high_score = score

# Loading in heart image
heart_image = pygame.image.load('The Heart of All Hearts.png') # Loading heart image
heart_image = pygame.transform.scale(heart_image, (30, 30)) # Scaling heart image

start = False  # Indicates if the game has started
pause = False  # Indicates if the game is paused

# Main game loop
while True:
    # Event handling
    # TODO Task 4: Add your name
    name = "Karen E. Baez"
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # Quit the game
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_speed -= 6  # Move paddle left
            if event.key == pygame.K_RIGHT:
                player_speed += 6  # Move paddle right
            if event.key == pygame.K_SPACE:
                start = True  # Start the ball movement
            if event.key == pygame.K_ESCAPE:
                pause = not pause # (NEW) Pauses all movement and player input
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                player_speed += 6  # Stop moving left
            if event.key == pygame.K_RIGHT:
                player_speed -= 6  # Stop moving right

    # Game Logic
    if not pause:
        ball_movement()
        player_movement()

    # Visuals
    screen.fill(bg_color)  # Clear screen with background color
    pygame.draw.rect(screen, dark_blue, player)  # Draw player paddle
    # TODO Task 1: Change color of the ball
    pygame.draw.ellipse(screen, ball_color, ball)  # Draw ball
    player_text = basic_font.render(f'Score: {score}', False, score_color)  # Render player score
    screen.blit(player_text, (10, 10))  # Display score on screen
    player_high_score = basic_font.render(f'High Score: {high_score}', False, high_score_color)  # Render player high_score
    screen.blit(player_high_score, (10, 40))  # Display high_score on screen

    # Displays lives
    for i in range(player_lives):
        screen.blit(heart_image, (375+i*40, 10))

    if pause:
        pause_text = basic_font.render(f'PAUSED', False, black)  # Render pause text
        screen.blit(pause_text, (screen_width/2 - 40, screen_height/2))  # Display pause on screen

    # Update display
    pygame.display.flip()
    clock.tick(60)  # Maintain 60 frames per second