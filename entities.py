import random
import math
import pygame
from config import *

class Fish:
    def __init__(self, brain):
        self.x = CENTER[0]
        self.y = CENTER[1]
        self.direction = random.uniform(0, 360)
        self.speed = 0
        self.radius = 10
        self.alive = True
        self.score = 0
        self.brain = brain

    def update(self, ball):
        if not self.alive:
            return


        dx = ball.x - self.x
        dy = ball.y - self.y
        dist = math.hypot(dx, dy)
        dir_to_ball = math.degrees(math.atan2(dy, dx)) % 360
        rel_angle = ((dir_to_ball - self.direction + 180 + 360) % 360) - 180
        rel_angle_norm = rel_angle / 180.0
        dist_norm = min(dist / RADIUS, 1.0)
        speed_norm = self.speed / MAX_SPEED
        dist_to_border = RADIUS - math.sqrt((self.x - CENTER[0])**2 + (self.y - CENTER[1])**2)
        dist_to_border_norm = dist_to_border / RADIUS

        rel_direction = (ball.direction - self.direction + 180) % 360 - 180
        rel_direction_norm = rel_direction / 180

        turn, thrust = self.brain.think([speed_norm, rel_angle_norm, dist_norm, dist_to_border_norm, rel_direction_norm])


        self.direction += turn * TURN_SPEED
        self.direction %= 360


        if thrust:
            self.speed += ACCELERATION
        else:
            self.speed *= FRICTION
        self.speed = max(0, min(self.speed, MAX_SPEED))


        rad = math.radians(self.direction)
        self.x += math.cos(rad) * self.speed
        self.y += math.sin(rad) * self.speed


        dx_c = self.x - CENTER[0]
        dy_c = self.y - CENTER[1]
        dist_c = math.hypot(dx_c, dy_c)
        if dist_c + self.radius > RADIUS:
            angle_to_center = math.atan2(dy_c, dx_c)
            self.x = CENTER[0] + (RADIUS - self.radius) * math.cos(angle_to_center)
            self.y = CENTER[1] + (RADIUS - self.radius) * math.sin(angle_to_center)
            self.speed *= 0.5


        ball_collision = math.hypot(self.x - ball.x, self.y - ball.y) < self.radius + ball.radius
        border_collision = RADIUS - math.sqrt((self.x - CENTER[0])**2 + (self.y - CENTER[1])**2) <= 10
        if ball_collision or border_collision:
            if dist_to_border_norm < 0.07 and not border_collision:
                self.score = 0
            self.alive = False

        self.score += 1

    def draw(self, color, screen):
        if not self.alive:
            return
        rad = math.radians(self.direction)
        forward = self.x + self.radius * math.sin(rad + math.pi / 2), self.y - self.radius * math.cos(rad + math.pi / 2)
        left = self.x + self.radius * math.sin(rad + math.pi * 8 / 6), self.y - self.radius * math.cos(
            rad + math.pi * 8 / 6)
        right = self.x + self.radius * math.sin(rad - math.pi * 2 / 6), self.y - self.radius * math.cos(
            rad - math.pi * 2 / 6)
        pygame.draw.polygon(screen, color, (forward, left, right))



class Ball:
    def __init__(self):
        self.x = CENTER[0] + 100
        self.y = CENTER[1]
        self.direction = random.uniform(0, 360)  # in degrees
        self.speed = 4
        self.radius = BALL_RADIUS

    def update(self):
        rad = math.radians(self.direction)
        self.x += math.cos(rad) * self.speed
        self.y += math.sin(rad) * self.speed

        dx = self.x - CENTER[0]
        dy = self.y - CENTER[1]
        dist = math.hypot(dx, dy)

        if dist + self.radius > RADIUS:
            norm_x = dx / dist
            norm_y = dy / dist

            vx = math.cos(rad)
            vy = math.sin(rad)

            dot = vx * norm_x + vy * norm_y
            rx = vx - 2 * dot * norm_x
            ry = vy - 2 * dot * norm_y

            self.direction = math.degrees(math.atan2(ry, rx))
            self.direction += random.uniform(-RANDOM_ANGLE, RANDOM_ANGLE)
            self.direction %= 360

            overlap = dist + self.radius - RADIUS
            self.x -= overlap * norm_x
            self.y -= overlap * norm_y


    def draw(self, screen):
        pygame.draw.circle(screen, RED, (int(self.x), int(self.y)), self.radius)