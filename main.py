import pygame
import sys
import math
import random
from copy import deepcopy as copy
from config import *
from entities import *
from functions import *
from nn import Brain

render = "--no-render" not in sys.argv
dump_best_brain = "--dump-best" in sys.argv
import_file = "--import" in sys.argv
output_data = "--output-data" in sys.argv
best_fish = {'brain': None, 'score': 0}
if import_file:
    preset_file = input("Enter preset file name: ")


if render:
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("AI Fish Survival")
    clock = pygame.time.Clock()



def next_generation(old_fish):
    sorted_fish = sorted(old_fish, key=lambda f: f.score, reverse=True)
    if best_fish['score'] < sorted_fish[0].score:
        best_fish['brain'] = sorted_fish[0].brain
        best_fish['score'] = sorted_fish[0].score
    print(f"Best score: {sorted_fish[0].score}")
    survivors = sorted_fish[:INHERITORS]
    if output_data:
        print(survivors[0].brain.dump())

    new_fish = []
    while len(new_fish) < POPULATION_SIZE:
        parent = random.choice(survivors)
        child_brain = copy(parent.brain)
        child_brain.mutate()
        new_fish.append(Fish(brain=child_brain))

    return new_fish



generation = 1
ball = Ball()
fish_population = [Fish(Brain(NN_LAYERS_HEIGHTS)) for _ in range(POPULATION_SIZE)]

try:
    if render:
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            ball.update()
            alive = 0
            for f in fish_population:
                f.update(ball)
                if f.alive:
                    alive += 1

            if alive == 0:
                print(f"\nGeneration {generation} ended.")
                fish_population = next_generation(fish_population)
                ball = Ball()
                generation += 1


            screen.fill(BLACK)
            pygame.draw.circle(screen, WHITE, CENTER, RADIUS, 3)
            ball.draw(screen)
            for f in fish_population:
                distance = math.sqrt((f.x - ball.x) ** 2 + (f.y - ball.y) ** 2)
                f.draw(calculate_color(distance), screen)
            text = pygame.font.SysFont(None, 24).render(f"Generation: {generation}     Alive: {alive}", True, WHITE)
            screen.blit(text, (10, 10))
            pygame.display.flip()
            clock.tick(60)

    else:
        while True:
                ball.update()
                alive = 0
                for f in fish_population:
                    f.update(ball)
                    if f.alive:
                        alive += 1
        
                if alive == 0:
                    print(f"Generation {generation} ended.")
                    fish_population = next_generation(fish_population)
                    ball = Ball()
                    generation += 1
                    
finally:
    if dump_best_brain and best_fish['brain'] is not None:
        best_fish['brain'].dump_file(best_fish['score'])
