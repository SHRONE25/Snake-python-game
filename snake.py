import pygame
import random
import os
import time

# creating colors
s = random.randint(0, 255)
y = random.randint(0, 255)
z = random.randint(0, 255)
random_color = (s, y, z)

white = (255, 255, 255)
red = (255, 0, 00)
black = (0, 0, 0)
green = (56, 189, 52)

# initilize the pygame
x = pygame.init()

#this is for music playing  in game
pygame.mixer.init()
# pygame.mixer.music.load("Gamover.mp3") this is also included
# pygame.mixer.music.play()

# creating window
dis_width = 800
dis_height = 600
game_window = pygame.display.set_mode((dis_width, dis_height))
pygame.display.set_caption("My First Game")
pygame.display.update()


# giving bg to game
bgimg = pygame.image.load("snake play.jpg")
bgimg = pygame.transform.scale(bgimg,(dis_width,dis_height)).convert_alpha()

bgimg2 = pygame.image.load("snakehome.jpg")
bgimg2=pygame.transform.scale(bgimg2,(dis_width,dis_width)).convert_alpha()

# making clock
clock = pygame.time.Clock()

# myscore


# making score.txt
font = pygame.font.SysFont(None, 40)


def screen_text(text, color, x, y):
    screen_text = font.render(text, True, color)
    game_window.blit(screen_text, [x, y])


# making snake lenght


def Plote_snk(game_window, color, snklist, snake_size_x):
    for x1, y1 in snklist:
        # print(f"{x1},{y1}")
        pygame.draw.circle(
            game_window,
            color,
            [x1, y1],
            snake_size_x,
        )


# def Welcome(window,color,x,y)

#opening file for highscore


def PlayGame():
    if not os.path.exists("score.txt"):
        with open("score.txt", "w") as f:
            f.write(str(0))
            # making variable for Game loop
    snk_lenght = 1
    snk_list = []
    exit_game = False
    end_game = False
    snake_x = 10
    snake_y = 10
    snake_size_x = 10
    snake_size_y = 10  # snake size
    fps = 15  # speed
    velocity_x = 0
    velocity_y = 0
    x1 = dis_width / 2
    y1 = dis_height / 2
    food_x = random.randint(10, dis_width / 2)
    food_y = random.randint(10, dis_height / 2)
    score = 0
    foodsize = random.randint(5, 45)


    while not exit_game:

        with open("score.txt", "r") as f:
            highscore = f.read()


        if end_game:

            game_window.fill(black)
            game_window.blit(bgimg2, (0, 0))
            pygame.display.update()

            screen_text("Game Over! Press r for restart", red, 150, dis_height / 2)
            screen_text(
                " your score:".upper() + str(score),
                red,
                150,
                150,
            )
            pygame.display.update()
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    exit_game = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        exit_game = True
                    elif event.key == pygame.K_r:
                        PlayGame()
        else:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True

                if event.type == pygame.KEYDOWN:  # KEYDOWN  means you press any key
                    if event.key == pygame.K_LEFT :
                        # snake_x=+10
                        velocity_x = -snake_x
                        velocity_y = 0
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        # snake_x=+10
                        velocity_x = snake_x
                        velocity_y = 0

                    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                        # snake_y=+10
                        velocity_x = 0
                        velocity_y = snake_y
                    elif event.key == pygame.K_UP or event.key == pygame.K_w:
                        # snake_y = -10
                        velocity_x = 0
                        velocity_y = -snake_y
                    if event.key == pygame.K_i:
                        snk_lenght += 2
                    if event.key==pygame.K_p:
                        score+=10
                    if event.key == pygame.K_v:
                        fps+= 10
                    if event.key == pygame.K_a:
                        fps-= 10

            x1 += velocity_x
            y1 += velocity_y
            if abs(x1 - food_x) < 6 and abs(y1 - food_y) < 6:
                pygame.mixer.music.load("beep.mp3")
                pygame.mixer.music.play()
              
                score += 10
                # print("score.txt:",score.txt)
                snk_lenght += 2

                food_x = random.randint(10, int(dis_width / 2))
                food_y = random.randint(10, int(dis_height / 2))
                fps += 2

            # snake can travel boundry
            if x1 < -10:
                # end_game = True
                x1 = 800
            elif x1 > 800:
                x1 = 0
            if y1 < 0:
                y1 = 600
            elif y1 > 600:
                y1 = 0
                # game_window.fill(black)
                # pygame.display.update()


            game_window.fill(black)
            game_window.blit(bgimg,(0,0))
            pygame.display.update()

            head = []
            head.append(x1)

            head.append(y1)
            snk_list.append(head)
            # print(f"snakelist:{snk_list}")

            if len(snk_list) > snk_lenght:
                del snk_list[0]

            if head in snk_list[:-1]:
                end_game = True
                pygame.mixer.music.load("Gamover.mp3")
                pygame.mixer.music.play()
            if score > int(highscore):

                with open("score.txt","w") as f:
                     f.write(str(score))
                     highscore = score

            Plote_snk(game_window, green, snk_list, snake_size_y)
            pygame.draw.circle(game_window, red, [food_x, food_y], 5, foodsize)
            pygame.display.update()
            screen_text(
                "score:" + str(score),
                white,
                5,
                5,
            )
            screen_text("Highscore:"+str(highscore),white,15,30)

        pygame.display.update()
        clock.tick(fps)

    quit()
    # return score.txt


def Welcome():

    pygame.mixer.music.load("Snake Game.mp3")
    pygame.mixer.music.play()
    exit_game = False
    while not exit_game:

        game_window.fill(random_color)
        game_window.blit(bgimg2,(0,0))
        pygame.display.update()
        screen_text("Welcome to Nache Nagin".upper(),white, 200, 200)
        screen_text("press s to start".upper(),white, 250, 250)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                exit_game =True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_s:

                    PlayGame()
                elif event.key==pygame.K_q:
                    exit_game =True
                    pygame.quit()
        clock.tick(10)

Welcome()
quit()



