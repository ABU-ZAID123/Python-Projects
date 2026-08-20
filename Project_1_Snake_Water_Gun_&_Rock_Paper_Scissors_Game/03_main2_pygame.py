import pygame
import random
import sys

# ------------------ INIT ------------------
pygame.init()
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rock Paper Scissors")

font = pygame.font.SysFont(None, 32)
clock = pygame.time.Clock()

# ------------------ DATA ------------------
youDict = {'r': 1, 'p': 0, 's': -1}
reverseDict = {1: 'Rock', 0: 'Paper', -1: 'Scissors'}

computer = random.choice([1, 0, -1])
result_text = "Press R / P / S to play"
user_choice_text = ""
computer_choice_text = ""

# ------------------ MAIN LOOP ------------------
running = True
while running:
    screen.fill((30, 30, 30))   # background color

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                you = 'r'
            elif event.key == pygame.K_p:
                you = 'p'
            elif event.key == pygame.K_s:
                you = 's'
            else:
                you = None

            if you:
                for_computer = youDict[you]
                computer = random.choice([1, 0, -1])

                user_choice_text = f"You chose: {reverseDict[for_computer]}"
                computer_choice_text = f"Computer chose: {reverseDict[computer]}"

                if computer == for_computer:
                    result_text = "It's a Draw!"

                elif (computer == 1 and for_computer == 0) or \
                     (computer == 0 and for_computer == -1) or \
                     (computer == -1 and for_computer == 1):
                    result_text = "You Win!"

                else:
                    result_text = "You Lose!"

    # ------------------ DRAW TEXT ------------------
    text1 = font.render(user_choice_text, True, (255, 255, 255))
    text2 = font.render(computer_choice_text, True, (255, 255, 255))
    text3 = font.render(result_text, True, (0, 255, 0))

    screen.blit(text1, (50, 120))
    screen.blit(text2, (50, 160))
    screen.blit(text3, (50, 220))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
