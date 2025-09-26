import numpy as np
import pygame
import sys
import tensorflow
if len(sys.argv) != 2:
    sys.exit("Usage: python numberRecognitionAI.py model")
model = tensorflow.keras.models.load_model(sys.argv[1])
black = (0, 0, 0)
white = (255, 255, 255)
grey = (125, 125, 125)
pygame.init()
size = width, height = 600, 400
screen = pygame.display.set_mode(size)
font = None
smallFont = pygame.font.Font(font, 20)
largeFont = pygame.font.Font(font, 40)
rows, cols = 28, 28
offSet = 20
cellSize = 10
handwriting = [[0] * cols for i_ in range(rows)]
classification = None
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
    screen.fill(grey)
    click, i, i = pygame.mouse.get_pressed()
    if click == 1:
        mouse = pygame.mouse.get_pos()
    else:
        mouse = None
    cells = []
    for i in range(rows):
        row = []
        for j in range(cols):
            rect = pygame.Rect(
                offSet + j * cellSize,
                offSet + i * cellSize,
                cellSize, cellSize
            )
            if handwriting[i][j]:
                channel = 255 - (handwriting[i][j] * 255)
                pygame.draw.rect(screen, (channel, channel, channel), rect)
            else:
                pygame.draw.rect(screen, white, rect)
            pygame.draw.rect(screen, black, rect, 1)
            if mouse and rect.collidepoint(mouse):
                handwriting[i][j] = 250 / 255
                if i + 1 < rows:
                    handwriting[i + 1][j] = 220 / 255
                if j + 1 < cols:
                    handwriting[i][j + 1] = 220 / 255
                if i + 1 < rows and j + 1 < cols:
                    handwriting[i + 1][j + 1] = 190 / 255
    resetButton = pygame.Rect(
        30, offSet + rows * cellSize + 30,
        100, 30
    )
    resetText = smallFont.render("Reset", True, black)
    resetTextRect = resetText.get_rect()
    resetTextRect.center = resetButton.center
    pygame.draw.rect(screen, white, resetButton)
    screen.blit(resetText, resetTextRect)
    classifyButton = pygame.Rect(
        150, offSet + rows * cellSize + 30,
        100, 30
    )
    classifyText = smallFont.render("Classify", True, black)
    classifyTextRect = classifyText.get_rect()
    classifyTextRect.center = classifyButton.center
    pygame.draw.rect(screen, white, classifyButton)
    screen.blit(classifyText, classifyTextRect)
    if mouse and resetButton.collidepoint(mouse):
        handwriting = [[0] * cols for i in range(rows)]
        classification = None
    if mouse and classifyButton.collidepoint(mouse):
        classification = model.predict(
            [np.array(handwriting).reshape(1, 28, 28, 1)]
        ).argmax()
    if classification is not None:
        classificationText = largeFont.render(str(classification), True, white)
        classificationRect = classificationText.get_rect()
        gridSize = offSet * 2 + cellSize * cols
        classificationRect.center = (
            gridSize + ((width - gridSize) / 2),
            100
        )
        screen.blit(classificationText, classificationRect)
    pygame.display.flip()
