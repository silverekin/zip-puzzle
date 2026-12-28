"""All drawings of the game: garden, bamboo, pandas and buttons.

Everything is drawn with code. Shapes are drawn three times larger than needed
and then made smaller, which gives them smooth edges. Finished pictures are
kept in the "saved" dictionary, so each one is drawn only once.

A "pen" is a dictionary that remembers which surface we draw on, where its
point (0, 0) is, how large one unit is and how much the drawing is turned.
"""

import math
import random

import pygame

import theme

SMOOTH = 3  # how many times larger the shapes are drawn
WIDTH = 960
HEIGHT = 720

saved = {}


# ---------- Pen and simple shapes ----------

def new_pen(width, height, zoom=1):
    """Return a pen for a new empty picture of width x height pixels."""
    size = (round(width * SMOOTH), round(height * SMOOTH))
    surface = pygame.Surface(size, pygame.SRCALPHA)
    return {"surface": surface, "x": 0, "y": 0, "zoom": zoom * SMOOTH, "angle": 0}


def move_pen(pen, x, y, zoom=1, angle=0):
    """Return a pen that starts at (x, y), and may be scaled and turned."""
    new_x, new_y = to_surface(pen, x, y)
    return {
        "surface": pen["surface"], "x": new_x, "y": new_y,
        "zoom": pen["zoom"] * zoom, "angle": pen["angle"] + angle,
    }


def to_surface(pen, x, y):
    """Turn a point of the drawing into a point of the large surface."""
    angle = math.radians(pen["angle"])
    turned_x = x * math.cos(angle) - y * math.sin(angle)
    turned_y = x * math.sin(angle) + y * math.cos(angle)
    return pen["x"] + turned_x * pen["zoom"], pen["y"] + turned_y * pen["zoom"]


def finish(pen):
    """Return the finished picture in its real size, with smooth edges."""
    width, height = pen["surface"].get_size()
    size = (width // SMOOTH, height // SMOOTH)
    return pygame.transform.smoothscale(pen["surface"].premul_alpha(), size)


def paste(screen, image, x, y):
    """Put a finished picture on the screen."""
    screen.blit(image, (round(x), round(y)), special_flags=pygame.BLEND_PREMULTIPLIED)


def mix(color_1, color_2, amount):
    """Mix two colors. Amount 0 gives the first color, 1 gives the second."""
    result = []
    for i in range(3):
        result.append(round(color_1[i] + (color_2[i] - color_1[i]) * amount))
    return tuple(result)


def shape(pen, color, points):
    surface_points = []
    for x, y in points:
        surface_points.append(to_surface(pen, x, y))
    pygame.draw.polygon(pen["surface"], color, surface_points)


def oval(pen, color, x, y, width, height, angle=0):
    turned = move_pen(pen, x, y, 1, angle)
    points = []
    for step in range(60):
        turn = 2 * math.pi * step / 60
        points.append((math.cos(turn) * width / 2, math.sin(turn) * height / 2))
    shape(turned, color, points)


def line(pen, color, points, width):
    """Draw a thick line with round ends and corners through the points."""
    for i in range(len(points)):
        x, y = points[i]
        oval(pen, color, x, y, width, width)
        if i > 0:
            old_x, old_y = points[i - 1]
            length = math.hypot(x - old_x, y - old_y)
            if length > 0:
                side_x = -(y - old_y) / length * width / 2
                side_y = (x - old_x) / length * width / 2
                shape(pen, color, [
                    (old_x + side_x, old_y + side_y), (x + side_x, y + side_y),
                    (x - side_x, y - side_y), (old_x - side_x, old_y - side_y),
                ])


def arc(pen, color, x, y, width, height, start, end, thickness):
    """Draw a part of an oval as a line, from one angle to another."""
    points = []
    for step in range(13):
        turn = math.radians(start + (end - start) * step / 12)
        points.append((x + math.cos(turn) * width / 2, y + math.sin(turn) * height / 2))
    line(pen, color, points, thickness)


def box(pen, color, x, y, width, height, radius):
    """Draw a rectangle with round corners (it cannot be turned)."""
    left, top = to_surface(pen, x, y)
    zoom = pen["zoom"]
    rect = (round(left), round(top), round(width * zoom), round(height * zoom))
    pygame.draw.rect(pen["surface"], color, rect, border_radius=round(radius * zoom))


def glow(pen, color, x, y, size, strength):
    """Draw soft light: many circles, each smaller and stronger."""
    for step in range(30):
        part = step / 30
        alpha = round(strength * part * part)
        oval(pen, color + (alpha,), x, y, size * (1 - part), size * (1 - part))


def leaf(pen, color, x, y, length, angle, width=0.24):
    """Draw a pointed leaf. Angle 0 points right, 90 points down."""
    turned = move_pen(pen, x, y, 1, angle)
    upper = []
    lower = []
    for step in range(11):
        part = step / 10
        half = math.sin(math.pi * part ** 0.75) * length * width / 2
        upper.append((part * length, -half))
        lower.insert(0, (part * length, half))
    shape(turned, color, upper + lower)


# ---------- Bamboo ----------

def draw_stalk(pen, bamboo, length, width, gap):
    """Draw a bamboo stalk that grows up from (0, 0)."""
    count = max(1, round(length / gap))
    part = length / count
    for i in range(count):
        draw_stalk_part(pen, bamboo, -i * part, part, width)
    for i in range(count + 1):
        y = -i * part
        line(pen, bamboo["dark"], [(-width * 0.5, y), (width * 0.5, y)], width * 0.2)
        if bamboo["extra"] == "snow":
            oval(pen, (255, 255, 255), -width * 0.1, y - width * 0.2, width * 1.3, width * 0.55)


def draw_stalk_part(pen, bamboo, bottom, length, width):
    """Draw the piece of a stalk between two joints."""
    middle = bottom - length / 2
    if bamboo["shape"] == "bulge":
        oval(pen, bamboo["dark"], 0, middle, width * 1.75, length * 1.02)
        oval(pen, bamboo["stalk"], 0, middle, width * 1.5, length * 0.94)
        oval(pen, bamboo["light"], -width * 0.35, middle - length * 0.1, width * 0.35, length * 0.45)
        return

    top = bottom - length
    half = width / 2
    edge = mix(bamboo["stalk"], bamboo["dark"], 0.55)
    if bamboo["extra"] == "stripes":
        edge = mix(bamboo["stalk"], (120, 80, 20), 0.35)
    shape(pen, edge, [(-half, bottom), (half, bottom), (half, top), (-half, top)])
    shape(pen, bamboo["stalk"], [
        (-half * 0.85, bottom), (half * 0.5, bottom), (half * 0.5, top), (-half * 0.85, top)])
    if bamboo["extra"] == "stripes":
        for x in (-0.45, 0.35):
            line(pen, bamboo["dark"], [(half * x, bottom), (half * x, top)], width * 0.13)
    else:
        line(pen, bamboo["light"], [
            (-half * 0.4, bottom - length * 0.2), (-half * 0.4, top + length * 0.2)], width * 0.16)


def draw_shoot(pen, bamboo, length, width):
    """Draw a young, pointed bamboo shoot that grows up from (0, 0)."""
    draw_cone(pen, bamboo["dark"], 0, 3, length + 7, width + 5)
    draw_cone(pen, bamboo["stalk"], 0, 0, length, width)
    # The shoot is wrapped in leaves. Each one ends in a point at the side.
    for i in range(3):
        y = -length * (0.1 + i * 0.24)
        size = 1 - i * 0.24
        side = 1 - (i % 2) * 2
        draw_cone(pen, bamboo["dark"], side * width * 0.1, y, length * 0.42 * size, width * 0.94 * size)
        draw_cone(pen, bamboo["light"], side * width * 0.1, y + 2.5, length * 0.42 * size, width * 0.88 * size)
    leaf(pen, bamboo["leaf"], 0, -length * 0.9, bamboo["leaf_length"], -145, 0.4)
    leaf(pen, bamboo["leaf"], 0, -length * 0.9, bamboo["leaf_length"], -40, 0.4)


def draw_cone(pen, color, x, bottom, length, width):
    """Draw a pointed shape with round sides that stands on its wide end."""
    left = []
    right = []
    for step in range(11):
        part = step / 10
        half = width / 2 * (1 - part ** 1.8)
        left.append((x - half, bottom - part * length))
        right.insert(0, (x + half, bottom - part * length))
    shape(pen, color, left + right)


def draw_leaves(pen, bamboo, x, y, length, angles):
    """Draw a group of leaves that start at the same point."""
    dark = mix(bamboo["leaf"], bamboo["dark"], 0.35)
    for i in range(len(angles)):
        color = bamboo["leaf"]
        if i % 2 == 1:
            color = dark
        leaf(pen, color, x, y, length, angles[i])
        turn = math.radians(angles[i])
        middle_x = x + math.cos(turn) * length * 0.5
        middle_y = y + math.sin(turn) * length * 0.5
        if bamboo["extra"] == "snow":
            leaf(pen, (255, 255, 255), x + math.cos(turn) * length * 0.15,
                 y + math.sin(turn) * length * 0.15 - length * 0.06, length * 0.62, angles[i], 0.2)
        if bamboo["extra"] == "drops":
            oval(pen, (222, 244, 255), middle_x, middle_y, length * 0.17, length * 0.2)


def draw_bamboo(pen, bamboo):
    """Draw the bamboo of one cell. The cell is 100 x 100 units."""
    if bamboo["extra"] == "glow":
        glow(pen, (250, 252, 214), 50, 50, 100, 210)
    for x, height, width in bamboo["stalks"]:
        foot = move_pen(pen, x, 92)
        if bamboo["shape"] == "shoot":
            draw_shoot(foot, bamboo, height, width)
        else:
            draw_stalk(foot, bamboo, height, width, 20)
    if bamboo["shape"] != "shoot":
        for x, height, width in bamboo["stalks"]:
            top = 92 - height
            length = bamboo["leaf_length"]
            if x < 40:
                angles = [115, 55, -105]
            elif x > 60:
                angles = [65, 125, -75]
            else:
                angles = [-155, -30, 25]
            draw_leaves(pen, bamboo, x, top, min(length, 26), angles)


def draw_stump(pen, bamboo):
    """Draw what is left of the bamboo after Bao has eaten it."""
    for x, height, width in bamboo["stalks"]:
        width = min(width, 13)
        foot = move_pen(pen, x, 92)
        half = width / 2
        shape(foot, bamboo["dark"], [(-half - 1, 0), (half + 1, 0), (half + 1, -13), (-half - 1, -13)])
        shape(foot, bamboo["stalk"], [(-half, -1), (half, -1), (half, -13), (-half, -13)])
        oval(foot, bamboo["dark"], 0, -13, width + 2, 7)
        oval(foot, mix(bamboo["light"], (255, 250, 220), 0.6), 0, -13, width - 1, 4.5)


def get_bamboo(bamboo, cell_size, eaten):
    key = ("bamboo", bamboo["stalk"], cell_size, eaten)
    if key not in saved:
        pen = new_pen(cell_size, cell_size, cell_size / 100)
        if eaten:
            draw_stump(pen, bamboo)
        else:
            draw_bamboo(pen, bamboo)
        saved[key] = finish(pen)
    return saved[key]


# ---------- Pandas ----------
# A panda is about 100 units wide. Its point (0, 0) is on the ground between
# its feet. A "look" dictionary describes its body, pose and face.

def make_look(body_width, body_height, head, left_hand, right_hand):
    return {
        "body_width": body_width, "body_height": body_height, "head": head,
        "left_hand": left_hand, "right_hand": right_hand,
        "eyes": "open", "mouth": 0, "tilt": 0, "wears": "none",
    }


def head_height(look):
    """Return the y of the middle of the head."""
    return -look["body_height"] * 0.86 - 27 * look["head"]


def draw_panda(pen, look):
    """Draw a sitting panda."""
    width = look["body_width"]
    height = look["body_height"]
    middle = -height / 2 - 3

    # Body: line, shaded side, light side
    oval(pen, theme.PANDA_LINE, 0, middle, width + 5, height + 5)
    oval(pen, theme.PANDA_SHADE, 0, middle, width, height)
    oval(pen, theme.PANDA_WHITE, -width * 0.02, middle - height * 0.04, width * 0.93, height * 0.9)

    # Dark shoulders
    oval(pen, theme.PANDA_BLACK, 0, -height * 0.85, width * 0.86, height * 0.42)

    draw_foot(pen, -width * 0.38, width, -12)
    draw_foot(pen, width * 0.38, width, 12)

    shoulder_y = -height * 0.8
    arm = width * 0.26
    line(pen, theme.PANDA_BLACK, [(-width * 0.34, shoulder_y), look["left_hand"]], arm)
    line(pen, theme.PANDA_BLACK, [(width * 0.34, shoulder_y), look["right_hand"]], arm)

    if look["wears"] == "scarf":
        draw_scarf(pen, look)
    head_pen = move_pen(pen, 0, head_height(look), look["head"], look["tilt"])
    draw_head(head_pen, look)


def draw_foot(pen, x, body_width, angle):
    size = body_width * 0.36
    foot = move_pen(pen, x, -size * 0.42, size / 30, angle)
    oval(foot, theme.PANDA_BLACK, 0, 0, 30, 28)
    oval(foot, (204, 160, 160), 0, 3, 13, 11)
    for toe_x in (-7.5, 0, 7.5):
        oval(foot, (204, 160, 160), toe_x, -6 - (toe_x == 0) * 2, 5, 5.5)


def draw_scarf(pen, look):
    y = head_height(look) + 32 * look["head"]
    width = look["body_width"] * 0.95
    shape(pen, theme.SCARF_DARK, [(10, y), (30, y + 20), (17, y + 24), (4, y + 6)])
    shape(pen, theme.SCARF, [(6, y), (16, y + 25), (3, y + 25), (0, y + 4)])
    oval(pen, theme.SCARF_DARK, 0, y + 1, width, 19)
    oval(pen, theme.SCARF, 0, y - 1, width, 17)
    oval(pen, theme.SCARF_DARK, 7, y + 7, 12, 10)


def draw_head(pen, look):
    """Draw a head around (0, 0). It is about 90 units wide."""
    for side in (-1, 1):
        oval(pen, theme.PANDA_BLACK, side * 31, -27, 28, 28)
        oval(pen, theme.PANDA_EAR, side * 31, -25, 14, 14)

    draw_face_shape(pen, theme.PANDA_LINE, 94, 2.5)
    draw_face_shape(pen, theme.PANDA_SHADE, 89, 0)
    draw_face_shape(pen, theme.PANDA_WHITE, 87, -2.5)

    for side in (-1, 1):
        oval(pen, theme.BLUSH, side * 33, 17, 15, 9)
        oval(pen, theme.PANDA_BLACK, side * 20, 1, 24, 30, side * 30)
        draw_eye(pen, side * 18.5, 1, look["eyes"])

    draw_mouth(pen, look["mouth"])
    oval(pen, (46, 38, 42), 0, 12, 13, 9)
    oval(pen, (150, 134, 138), -2, 10, 4, 2.5)

    if look["wears"] == "flower":
        draw_flower(pen, 28, -31)
    if look["wears"] == "scarf":
        leaf(pen, (92, 150, 66), 0, -33, 24, -145, 0.45)
        leaf(pen, (132, 188, 84), 0, -33, 27, -50, 0.45)


def draw_face_shape(pen, color, width, extra):
    """Draw a round face that is widest at the cheeks."""
    points = []
    for step in range(72):
        turn = 2 * math.pi * step / 72
        height = 29 + extra  # below the cheeks
        if math.sin(turn) < 0:
            height = 42 + min(extra, 2.5)  # above the cheeks
        points.append((math.cos(turn) * width / 2, 7 + math.sin(turn) * height))
    shape(pen, color, points)


def draw_eye(pen, x, y, kind):
    if kind == "happy":
        arc(pen, theme.PANDA_WHITE, x, y + 3, 13, 12, 180, 360, 3)
    else:
        oval(pen, (26, 20, 26), x, y, 15, 16)
        oval(pen, (255, 255, 255), x + 2.5, y - 3, 6.5, 6.5)
        oval(pen, (220, 214, 224), x - 3, y + 3.5, 3, 3)


def draw_mouth(pen, amount):
    """Draw the mouth. Amount 0 is a closed smile, 1 is wide open."""
    if amount > 0.1:
        oval(pen, (128, 54, 58), 0, 20 + amount * 3, 17, 5 + amount * 13)
        oval(pen, (236, 134, 130), 0, 22 + amount * 6, 10, 2 + amount * 5)
    else:
        arc(pen, (92, 70, 74), -4.5, 18, 9, 8, 0, 180, 2.2)
        arc(pen, (92, 70, 74), 4.5, 18, 9, 8, 0, 180, 2.2)


def draw_flower(pen, x, y):
    for i in range(5):
        turn = math.radians(i * 72 - 90)
        oval(pen, (242, 140, 160), x + math.cos(turn) * 6.5, y + math.sin(turn) * 6.5, 10, 10)
    oval(pen, (255, 224, 130), x, y, 7, 7)


def draw_lying_panda(pen, look):
    """Draw a panda that lies on its tummy with its head on the left."""
    oval(pen, theme.PANDA_LINE, 34, -28, 91, 59)
    oval(pen, theme.PANDA_SHADE, 34, -28, 86, 54)
    oval(pen, theme.PANDA_WHITE, 33, -31, 80, 47)
    oval(pen, theme.PANDA_WHITE, 78, -34, 14, 14)
    oval(pen, theme.PANDA_BLACK, 62, -10, 40, 21, -8)
    oval(pen, theme.PANDA_BLACK, 6, -28, 36, 50)
    head_pen = move_pen(pen, -14, -32 + look["breath"] * 0.8, look["head"], look["tilt"])
    draw_head(head_pen, look)
    oval(pen, theme.PANDA_BLACK, -38, -5, 27, 14, 6)
    oval(pen, theme.PANDA_BLACK, 12, -5, 27, 14, -6)


def bao_look():
    look = make_look(58, 44, 0.98, (-25, -16), (25, -16))
    look["wears"] = "scarf"
    return look


def get_small_bao(cell_size):
    """Return the Bao that walks on the board."""
    key = ("small bao", cell_size)
    if key not in saved:
        pen = new_pen(cell_size, cell_size, cell_size / 100)
        # The number tag may cover the feet, but never the face.
        draw_panda(move_pen(pen, 50, 81, 0.67), bao_look())
        saved[key] = finish(pen)
    return saved[key]


def get_menu_bao():
    """Return the large Bao of the menu, who waves and holds a bamboo."""
    if "menu bao" not in saved:
        pen = new_pen(410, 420, 2.7)
        feet = move_pen(pen, 74, 146)
        draw_shadow(feet, 88)
        look = bao_look()
        look["left_hand"] = (-37, -34)
        look["right_hand"] = (59, -74)
        look["mouth"] = 0.5
        look["tilt"] = 4
        draw_panda(feet, look)
        stick = move_pen(feet, -42, 0, 1, -5)
        draw_stalk(stick, theme.CLASSIC, 112, 8, 28)
        draw_leaves(stick, theme.CLASSIC, 0, -112, 26, [-160, -20, -80, 25])
        draw_leaves(stick, theme.CLASSIC, 0, -84, 20, [165])
        oval(feet, theme.PANDA_BLACK, -40, -34, 17, 14)
        saved["menu bao"] = finish(pen)
    return saved["menu bao"]


def draw_shadow(pen, width):
    oval(pen, (70, 60, 50, 60), 0, -2, width, width * 0.16)


def draw_eating_bao(screen, bamboo, part, center_x, ground_y):
    """Draw Bao eating a bamboo. Part goes from 0 (whole) to 1 (eaten)."""
    zoom = 2.3
    pen = new_pen(400, 310, zoom)
    feet = move_pen(pen, 68, 126)
    draw_shadow(feet, 84)

    length = 70 * (1 - part)
    look = bao_look()
    if part <= 0.88:
        chew = (1 + math.sin(part * math.pi * 16)) / 2
        look["mouth"] = 0.2 + chew * 0.8
        look["left_hand"] = (-15, -30)
        look["right_hand"] = (6 + length * 0.35, -31)
    else:
        look["eyes"] = "happy"
    draw_panda(feet, look)

    if part <= 0.88:
        # One end is in the mouth, the leaves are on the other end.
        stick = move_pen(feet, 3, head_height(look) + 23, 1, 98)
        draw_stalk(stick, bamboo, length, 8, 18)
        draw_leaves(stick, bamboo, 0, -length, 18, [-130, -50, -90])
        x, y = look["right_hand"]
        oval(feet, theme.PANDA_BLACK, x, y, 16, 15)
        draw_crumbs(feet, bamboo, part, head_height(look) + 32)
    paste(screen, finish(pen), center_x - 68 * zoom, ground_y - 126 * zoom)


def draw_crumbs(pen, bamboo, part, mouth_y):
    """Draw small pieces of bamboo that fall from the mouth."""
    for i in range(5):
        fall = (part * 5 + i * 0.2) % 1
        x = (i - 2) * 7 * (0.4 + fall)
        y = mouth_y + fall * fall * 46
        leaf(pen, bamboo["leaf"], x, y, 5, i * 70, 0.7)


# ---------- The full family ----------

def draw_family_member(pen, name, breath):
    """Draw one member of the family. Breath goes from -1 to 1."""
    if name == "father":
        look = make_look(116, 98, 1.05, (-56, -26), (16, -44))
        look["tilt"] = -4
        look["eyes"] = "happy"
    elif name == "mother":
        look = make_look(100, 88, 1.0, (-15, -38), (15, -38))
        look["wears"] = "flower"
        look["tilt"] = -7
        look["eyes"] = "happy"
    elif name == "bao":
        look = make_look(76, 58, 0.98, (-49, -78), (49, -78))
        look["wears"] = "scarf"
        look["eyes"] = "happy"
        look["mouth"] = 0.75
    else:
        look = make_look(0, 0, 0.8, (0, 0), (0, 0))
        look["eyes"] = "happy"
        look["tilt"] = -6
        look["breath"] = breath
        draw_lying_panda(pen, look)
        return
    look["body_width"] = look["body_width"] * (1 + 0.012 * breath)
    look["body_height"] = look["body_height"] * (1 + 0.018 * breath)
    draw_panda(pen, look)


# name, x, ground y, size, delay of the breath
FAMILY = [
    ("father", 385, 540, 1.75, 0),
    ("mother", 583, 548, 1.6, 2),
    ("bao", 290, 600, 1.12, 4),
    ("baby", 486, 612, 1.1, 6),
]
BREATH_STEPS = 10


def get_family_picture(name, size, step):
    key = ("family", name, step)
    if key not in saved:
        pen = new_pen(170 * size, 190 * size, size)
        ground = move_pen(pen, 85, 182)
        draw_shadow(ground, 110)
        breath = math.sin(2 * math.pi * step / BREATH_STEPS)
        draw_family_member(ground, name, breath)
        saved[key] = finish(pen)
    return saved[key]


def draw_family(screen, time):
    for name, x, ground_y, size, delay in FAMILY:
        step = (time // 320 + delay) % BREATH_STEPS
        image = get_family_picture(name, size, step)
        paste(screen, image, x - 85 * size, ground_y - 182 * size)


# ---------- Garden ----------

def draw_sky(surface, scene, horizon):
    for y in range(horizon + 1):
        color = mix(scene["sky_top"], scene["sky_low"], y / horizon)
        pygame.draw.line(surface, color, (0, y), (WIDTH, y))


def draw_light(pen, scene, x, y):
    """Draw the sun or the moon, and stars at night."""
    if scene["light"] is None:
        return
    if scene["weather"] == "night":
        dots = random.Random(3)
        for i in range(70):
            size = dots.choice([1.5, 2, 3])
            oval(pen, (232, 236, 255), dots.randrange(WIDTH), dots.randrange(210), size, size)
    glow(pen, scene["light"], x, y, 190, 130)
    oval(pen, scene["light"], x, y, 58, 58)


def draw_hills(pen, scene, horizon):
    far = mix(scene["hill"], scene["sky_low"], 0.5)
    for x, width, height in [(130, 520, 150), (520, 560, 110), (880, 520, 170)]:
        oval(pen, far, x, horizon + 10, width, height)
    for x, width, height in [(-20, 420, 90), (330, 460, 70), (700, 460, 84), (1000, 360, 110)]:
        oval(pen, scene["hill"], x, horizon + 10, width, height)


def draw_roof(pen, scene, y, width, height):
    """Draw a temple roof with raised corners. Its lower edge is at y."""
    half = width / 2
    left = []
    right = []
    for step in range(13):
        part = step / 12
        x = half * (0.3 + 0.7 * part)
        drop = height * (part ** 0.6)
        if part > 0.8:
            drop = drop - height * (part - 0.8) * 0.9
        left.insert(0, (-x, y - height + drop))
        right.append((x, y - height + drop))
    lower = [(half * 0.86, y + height * 0.06), (0, y - height * 0.04), (-half * 0.86, y + height * 0.06)]
    shape(pen, scene["roof"], left + right + lower)

    # Rows of roof tiles
    tile = mix(scene["roof"], (255, 255, 255), 0.16)
    for i in range(-4, 5):
        line(pen, tile, [(i * half * 0.06, y - height * 0.95), (i * half * 0.17, y - height * 0.1)], 1.2)
    ridge = mix(scene["roof"], (0, 0, 0), 0.25)
    if scene["weather"] == "snow":
        ridge = (250, 252, 255)
        line(pen, ridge, left[-7:], 5)
        line(pen, ridge, right[:7], 5)
    line(pen, ridge, [(-half * 0.32, y - height), (half * 0.32, y - height)], 5)


def draw_temple(pen, scene):
    """Draw a temple with two roofs. Its floor is at y = 0."""
    dark = mix(scene["roof"], (90, 50, 40), 0.45)
    box(pen, mix(scene["rock"], (255, 255, 255), 0.15), -78, -8, 156, 10, 2)
    box(pen, scene["wall"], -62, -52, 124, 46, 1)
    for x in (-62, -32, 26, 56):
        box(pen, dark, x, -54, 6, 48, 0)
    window = mix(scene["wall"], (255, 236, 170), 0.5)
    if scene["weather"] == "night":
        window = (255, 214, 122)
    box(pen, dark, -20, -44, 40, 38, 1)
    box(pen, window, -17, -41, 15.5, 35, 0)
    box(pen, window, 1.5, -41, 15.5, 35, 0)
    draw_roof(pen, scene, -48, 196, 34)
    box(pen, scene["wall"], -34, -98, 68, 20, 0)
    for x in (-34, -10, 6, 29):
        box(pen, dark, x, -98, 5, 20, 0)
    draw_roof(pen, scene, -94, 134, 32)


def draw_sand(pen, scene, horizon, rocks):
    """Draw raked sand: long waves, and rings around the rocks."""
    shape(pen, scene["sand"], [(0, horizon), (WIDTH, horizon), (WIDTH, HEIGHT), (0, HEIGHT)])
    y = horizon + 14
    gap = 9
    while y < HEIGHT:
        points = []
        for x in range(0, WIDTH + 41, 40):
            points.append((x, y + math.sin(x / 90 + y / 60) * 4))
        line(pen, scene["line"], points, 1.6)
        gap = gap + 0.35
        y = y + gap
    for x, y, size in rocks:
        for ring in range(5, 0, -1):
            width = (92 + ring * 24) * size
            height = (34 + ring * 13) * size
            oval(pen, scene["line"], x, y, width, height)
            oval(pen, scene["sand"], x, y, width - 4, height - 3.4)


def draw_rock(pen, scene):
    """Draw a large and a small rock with moss on top."""
    dark = mix(scene["rock"], (40, 40, 50), 0.3)
    for x, width, height in [(26, 46, 30), (-12, 72, 54)]:
        oval(pen, dark, x, -height * 0.36, width, height)
        oval(pen, scene["rock"], x - 2, -height * 0.42, width * 0.92, height * 0.86)
        oval(pen, scene["moss"], x - 2, -height * 0.66, width * 0.74, height * 0.4)
        oval(pen, scene["moss"], x - width * 0.2, -height * 0.52, width * 0.34, height * 0.34)
        light = mix(scene["moss"], (255, 255, 230), 0.25)
        oval(pen, light, x - width * 0.1, -height * 0.74, width * 0.34, height * 0.13)


def draw_lantern(pen, scene):
    """Draw a stone lantern. Its foot is at y = 0."""
    stone = mix(scene["rock"], (255, 255, 255), 0.2)
    dark = mix(scene["rock"], (40, 40, 50), 0.25)
    window = (255, 226, 150)
    if scene["weather"] == "night":
        glow(pen, (255, 214, 120), 0, -80, 190, 150)
    oval(pen, dark, 0, -1, 62, 16)
    box(pen, stone, -24, -12, 48, 11, 4)
    shape(pen, dark, [(-11, -10), (11, -10), (8, -58), (-8, -58)])
    shape(pen, stone, [(-11, -10), (4, -10), (3, -58), (-8, -58)])
    box(pen, dark, -23, -65, 46, 9, 3)
    box(pen, stone, -23, -66, 46, 6, 3)
    box(pen, stone, -16, -94, 32, 29, 2)
    box(pen, dark, -10, -90, 20, 21, 2)
    box(pen, window, -8, -88, 16, 17, 2)
    shape(pen, dark, [(-34, -92), (-30, -97), (-10, -112), (10, -112), (30, -97), (34, -92)])
    shape(pen, stone, [(-31, -95), (-10, -112), (10, -112), (24, -100), (0, -97)])
    oval(pen, dark, 0, -115, 13, 14)
    oval(pen, stone, -1, -116, 9, 10)
    oval(pen, scene["moss"], -14, -106, 22, 7, -28)


def draw_tall_bamboo(pen, bamboo, x, ground, width, length):
    """Draw a tall bamboo at the side of the garden."""
    foot = move_pen(pen, x, ground, 1, (480 - x) * 0.006)
    draw_stalk(foot, bamboo, length, width, 74)
    size = 46 + bamboo["leaf_length"] * 0.6
    for i in range(4):
        y = -length * (0.42 + i * 0.17)
        if (i + x) % 2 == 0:
            angles = [28, 62, -12]
        else:
            angles = [152, 118, 192]
        draw_leaves(foot, bamboo, 0, y, size, angles)


def draw_far_bamboo(pen, scene, bamboo, horizon):
    """Draw a pale row of bamboo between the hills and the sand."""
    spots = random.Random(8)
    color = mix(mix(bamboo["leaf"], scene["hill"], 0.55), scene["sky_low"], 0.2)
    dark = mix(color, scene["hill"], 0.4)
    for i in range(46):
        x = i * 21 + spots.randrange(-7, 8)
        height = spots.randrange(34, 74)
        line(pen, dark, [(x, horizon + 2), (x + 2, horizon - height)], 2.4)
        for j in range(4):
            leaf(pen, color, x + 1, horizon - height + j * 11, 20, spots.choice([25, 50, 130, 155]), 0.3)


def draw_weather(surface, scene, horizon):
    """Add mist or puddles over the garden."""
    pen = new_pen(WIDTH, HEIGHT)
    if scene["weather"] == "mist":
        for y in range(horizon - 90, HEIGHT, 95):
            for i in range(26):
                size = 1 - i / 26
                oval(pen, (240, 244, 246, 6 * i), 480 + math.sin(y) * 160, y, 1300 * size, 74 * size)
    if scene["weather"] == "rain":
        for x, y, width in [(108, 660, 130), (852, 370, 120), (800, 690, 110), (120, 330, 90)]:
            oval(pen, (150, 178, 190), x, y, width, width * 0.26)
            oval(pen, (190, 214, 222), x, y + 2, width * 0.94, width * 0.21)
            oval(pen, (226, 240, 244), x - width * 0.15, y, width * 0.4, width * 0.06)
    paste(surface, finish(pen), 0, 0)


def get_background(bamboo, scene, layout_name):
    """Return the garden picture of a screen."""
    key = ("background", bamboo["stalk"], layout_name)
    if key in saved:
        return saved[key]

    layout = theme.LAYOUTS[layout_name]
    horizon = layout["horizon"]
    image = pygame.Surface((WIDTH, HEIGHT)).convert()
    draw_sky(image, scene, horizon)

    pen = new_pen(WIDTH, HEIGHT)
    x, y = layout["light"]
    draw_light(pen, scene, x, y)
    paste(image, finish(pen), 0, 0)

    pen = new_pen(WIDTH, HEIGHT)
    draw_hills(pen, scene, horizon)
    draw_far_bamboo(pen, scene, bamboo, horizon)
    draw_sand(pen, scene, horizon, layout["rocks"])
    if layout["temple"] is not None:
        x, y, size = layout["temple"]
        draw_temple(move_pen(pen, x, y, size), scene)
    paste(image, finish(pen), 0, 0)
    draw_weather(image, scene, horizon)

    pen = new_pen(WIDTH, HEIGHT)
    if layout_name == "ending":
        draw_ending_grove(pen)
    x, y, size = layout["lantern"]
    draw_lantern(move_pen(pen, x, y, size), scene)
    for x, y, size in layout["rocks"]:
        draw_rock(move_pen(pen, x, y, size), scene)
    for x, width in layout["bamboo"]:
        draw_tall_bamboo(pen, bamboo, x, HEIGHT - 20 + x % 7, width, 660 - x % 5 * 30)
        oval(pen, mix(scene["moss"], (40, 50, 40), 0.2), x, HEIGHT - 12 + x % 7, 52, 24)
        oval(pen, scene["moss"], x - 2, HEIGHT - 14 + x % 7, 46, 18)
    paste(image, finish(pen), 0, 0)
    saved[key] = image
    return image


def draw_ending_grove(pen):
    """Draw the bamboos of all ten gardens behind the family."""
    moss = theme.FAMILY_DAY["moss"]
    for x in range(0, WIDTH + 60, 80):
        oval(pen, mix(moss, (60, 80, 40), 0.25), x, 450, 170, 70 + x % 3 * 8)
    for x in range(-30, WIDTH + 60, 90):
        oval(pen, moss, x, 440, 180, 66 + x % 4 * 6)
    for i in range(20):
        bamboo = theme.GARDENS[i % 10][0]
        x = 22 + i * 48
        draw_tall_bamboo(pen, bamboo, x, 440 + (i % 3) * 12, 11, 470 + (i * 37) % 60)
        for angle in (-150, -115, -65, -30):
            leaf(pen, mix(moss, (70, 110, 50), 0.4), x, 446 + (i % 3) * 12, 17, angle, 0.3)
    # The family has already eaten a lot.
    for i, x, y in [(1, 170, 528), (2, 700, 566), (6, 757, 540), (3, 128, 556)]:
        draw_stump(move_pen(pen, x - 40, y - 60, 0.75), theme.GARDENS[i][0])


# ---------- Falling leaves, petals, snow and fireflies ----------

def get_falling_picture(kind, color, step):
    key = ("falling", kind, color, step)
    if key not in saved:
        pen = new_pen(28, 28)
        if kind == "snow":
            oval(pen, color, 14, 14, 4 + step % 4, 4 + step % 4)
        elif kind == "firefly":
            glow(pen, color, 14, 14, 26, 40 + step * 25)
            oval(pen, (255, 255, 220), 14, 14, 4, 4)
        elif kind == "petal":
            oval(pen, color, 14, 14, 13, 8, step * 45)
            oval(pen, mix(color, (255, 255, 255), 0.4), 13, 13, 7, 4, step * 45)
        else:
            turn = math.radians(step * 45)
            leaf(pen, color, 14 - math.cos(turn) * 10, 14 - math.sin(turn) * 10, 20, step * 45, 0.42)
        saved[key] = finish(pen)
    return saved[key]


def draw_falling(screen, scene, time):
    """Draw slowly falling things. Their places depend only on the time."""
    if scene["falling"] == "none":
        return
    for i in range(26):
        sway = math.sin(time / 900 + i * 1.7)
        x = (i * 211) % WIDTH + sway * 22
        if scene["falling"] == "firefly":
            y = 260 + (i * 137) % 420 + math.cos(time / 1300 + i) * 18
            step = round((1 + math.sin(time / 500 + i * 2)) * 3.5)
        else:
            y = (i * 173 + time * (0.022 + i % 4 * 0.006)) % (HEIGHT + 40) - 30
            step = (time // 260 + i) % 8
        image = get_falling_picture(scene["falling"], scene["falling_color"], step)
        paste(screen, image, x - 14, y)


# ---------- Board ----------

def get_tray(scene, size):
    """Return the frame that lies under the stones."""
    key = ("tray", scene["tray"], size)
    if key not in saved:
        pen = new_pen(size + 40, size + 40)
        box(pen, (50, 40, 40, 50), 8, 13, size + 24, size + 24, 20)
        box(pen, mix(scene["tray"], (60, 40, 30), 0.3), 8, 9, size + 24, size + 24, 18)
        box(pen, scene["tray"], 8, 7, size + 24, size + 23, 18)
        box(pen, mix(scene["tray"], (60, 40, 30), 0.18), 16, 16, size + 8, size + 8, 13)
        saved[key] = finish(pen)
    return saved[key]


def get_stone(color, cell_size):
    key = ("stone", color, cell_size)
    if key not in saved:
        pen = new_pen(cell_size, cell_size)
        size = cell_size - 5
        radius = cell_size * 0.15
        box(pen, mix(color, (70, 60, 50), 0.32), 2.5, 4, size, size, radius)
        box(pen, mix(color, (255, 255, 255), 0.6), 2.5, 2, size, size - 1, radius)
        box(pen, color, 3.5, 3.5, size - 2, size - 3, radius)
        saved[key] = finish(pen)
    return saved[key]


def get_dot(color, radius):
    key = ("dot", color, radius)
    if key not in saved:
        pen = new_pen(radius * 2 + 1, radius * 2 + 1)
        oval(pen, color, radius + 0.5, radius + 0.5, radius * 2 + 1, radius * 2 + 1)
        saved[key] = finish(pen)
    return saved[key]


def draw_ribbon(screen, centers, radius, color):
    """Draw a thick line with round corners through the cell centers."""
    dot = get_dot(color, radius)
    for i in range(len(centers)):
        x, y = centers[i]
        paste(screen, dot, x - radius, y - radius)
        if i > 0:
            old_x, old_y = centers[i - 1]
            left = min(x, old_x)
            top = min(y, old_y)
            if y == old_y:
                rect = (left, y - radius, abs(x - old_x), 2 * radius + 1)
            else:
                rect = (x - radius, top, 2 * radius + 1, abs(y - old_y))
            pygame.draw.rect(screen, color, rect)


def draw_moss_path(screen, centers, cell_size):
    radius = round(cell_size * 0.16)
    draw_ribbon(screen, centers, radius + 2, theme.MOSS_DARK)
    draw_ribbon(screen, centers, radius, theme.MOSS)

    # Small tufts make the ribbon look like moss.
    for i in range(1, len(centers)):
        x, y = centers[i]
        old_x, old_y = centers[i - 1]
        for j in range(6):
            part = (j + 0.5) / 6
            side = ((i * 5 + j * 7) % 5 - 2) * radius * 0.3
            tuft_x = old_x + (x - old_x) * part
            tuft_y = old_y + (y - old_y) * part
            if y == old_y:
                tuft_y = tuft_y + side
            else:
                tuft_x = tuft_x + side
            size = 1 + (i + j) % 3 + radius // 12
            color = theme.MOSS_LIGHT
            if (i + j) % 4 == 0:
                color = theme.MOSS_DEEP
            paste(screen, get_dot(color, size), tuft_x - size, tuft_y - size)


def get_number_tag(number, cell_size):
    """Return a round paper tag with a number on it."""
    key = ("tag", number, cell_size)
    if key not in saved:
        radius = round(cell_size * 0.19)
        pen = new_pen(radius * 2, radius * 2)
        oval(pen, theme.INK, radius, radius, radius * 2, radius * 2)
        oval(pen, theme.PAPER, radius, radius, radius * 2 - 4, radius * 2 - 4)
        image = finish(pen)
        text = get_text(str(number), round(radius * 1.75), theme.INK)
        image.blit(text, text.get_rect(center=(radius, radius + 1)))
        saved[key] = image
    return saved[key]


# ---------- Text, paper and buttons ----------

def get_text(text, size, color):
    key = ("text", text, size, color)
    if key not in saved:
        font = pygame.font.Font(None, size)
        saved[key] = font.render(text, True, color).convert_alpha()
    return saved[key]


def draw_text(screen, text, size, color, center):
    image = get_text(text, size, color)
    screen.blit(image, image.get_rect(center=center))


def draw_title(screen, text, size, center):
    """Draw large text with a pale edge, so it is readable on any garden."""
    for step in range(12):
        turn = 2 * math.pi * step / 12
        x = center[0] + round(math.cos(turn) * 4)
        y = center[1] + round(math.sin(turn) * 4)
        draw_text(screen, text, size, theme.PAPER, (x, y))
    draw_text(screen, text, size, theme.TITLE_GREEN, center)


def draw_paper(screen, rect, color=theme.PAPER):
    """Draw a sheet of paper with round corners."""
    key = ("paper", rect.width, rect.height, color)
    if key not in saved:
        pen = new_pen(rect.width, rect.height + 4)
        box(pen, (60, 44, 34, 70), 0, 3, rect.width, rect.height, 12)
        box(pen, theme.PAPER_EDGE, 0, 0, rect.width, rect.height, 12)
        box(pen, color, 2, 2, rect.width - 4, rect.height - 4, 10)
        saved[key] = finish(pen)
    paste(screen, saved[key], rect.x, rect.y)


def draw_button(screen, rect, text, hovered, enabled):
    """Draw a button. Every button of the game is drawn here."""
    color = theme.BUTTON
    text_color = theme.INK
    if not enabled:
        color = theme.BUTTON_OFF
        text_color = theme.TEXT_OFF
    elif hovered:
        color = theme.BUTTON_HOVER
    draw_paper(screen, rect, color)
    draw_text(screen, text, round(rect.height * 0.64), text_color, rect.center)
