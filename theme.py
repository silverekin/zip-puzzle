"""Texts, colors and the look of the ten gardens. Colors are (red, green, blue)."""

# ---------- Texts ----------

GAME_NAME = "Bao's Bamboo Garden"

STORY = [
    "Winter was long, and Bao's family is hungry.",
    "Behind the old temple lie ten quiet bamboo gardens.",
    "The gardener lets Bao in, with one rule:",
    "\"Follow the numbers,",
    "and step on every stone just once.\"",
]

ENDING = [
    "Ten gardens, one very full family.",
    "Thank you for helping Bao!",
]

HINT = "Drag or click to walk   |   Go back to undo   |   R: restart   |   Esc: menu"

# ---------- Colors used on every screen ----------

INK = (62, 50, 46)
SOFT_INK = (112, 96, 86)
PAPER = (252, 246, 230)
PAPER_EDGE = (190, 164, 126)
BUTTON = (246, 228, 190)
BUTTON_HOVER = (255, 243, 214)
BUTTON_OFF = (226, 218, 202)
TEXT_OFF = (172, 160, 146)
TITLE_GREEN = (70, 118, 56)

MOSS = (104, 150, 62)
MOSS_DARK = (62, 98, 42)
MOSS_LIGHT = (138, 182, 86)
MOSS_DEEP = (84, 128, 52)

PANDA_WHITE = (255, 252, 246)
PANDA_SHADE = (234, 226, 218)
PANDA_BLACK = (64, 56, 62)
PANDA_LINE = (92, 78, 80)
PANDA_EAR = (112, 92, 98)
BLUSH = (250, 188, 178)
SCARF = (72, 112, 164)
SCARF_DARK = (50, 82, 128)

# ---------- Bamboo ----------
# stalk, dark, light: colors of the stalk, its joints and its shiny side
# leaf: color of the leaves, leaf_length: their length in a cell of 100 units
# stalks: (x, height, width) of every stalk in a cell of 100 units
# shape: "plain", "shoot" (young and pointed) or "bulge" (swollen between joints)
# extra: "none", "stripes", "drops", "snow" or "glow"

# The number tag stands in front of the middle, so the stalks are spread out.
THREE_STALKS = [(21, 54, 10), (50, 76, 11), (79, 62, 10)]
TWO_STALKS = [(26, 54, 14), (74, 65, 14)]

FRESH = {
    "stalk": (176, 216, 104), "dark": (116, 168, 62), "light": (214, 238, 150),
    "leaf": (134, 194, 74), "leaf_length": 15, "shape": "shoot", "extra": "none",
    "stalks": [(20, 42, 20), (80, 48, 20), (50, 72, 24)],
}
CLASSIC = {
    "stalk": (84, 160, 78), "dark": (44, 106, 52), "light": (140, 200, 120),
    "leaf": (48, 126, 62), "leaf_length": 30, "shape": "plain", "extra": "none",
    "stalks": THREE_STALKS,
}
GOLDEN = {
    "stalk": (240, 188, 52), "dark": (180, 120, 24), "light": (255, 226, 126),
    "leaf": (176, 176, 52), "leaf_length": 22, "shape": "plain", "extra": "none",
    "stalks": THREE_STALKS,
}
STRIPED = {
    "stalk": (255, 224, 84), "dark": (70, 140, 62), "light": (255, 240, 160),
    "leaf": (112, 174, 72), "leaf_length": 22, "shape": "plain", "extra": "stripes",
    "stalks": TWO_STALKS,
}
MISTY = {
    "stalk": (126, 160, 184), "dark": (72, 104, 130), "light": (186, 210, 224),
    "leaf": (104, 142, 154), "leaf_length": 24, "shape": "plain", "extra": "none",
    "stalks": THREE_STALKS,
}
SWOLLEN = {
    "stalk": (130, 184, 92), "dark": (66, 118, 58), "light": (190, 224, 148),
    "leaf": (64, 146, 104), "leaf_length": 20, "shape": "bulge", "extra": "drops",
    "stalks": TWO_STALKS,
}
CRIMSON = {
    "stalk": (198, 66, 50), "dark": (128, 34, 34), "light": (236, 128, 100),
    "leaf": (232, 142, 50), "leaf_length": 22, "shape": "plain", "extra": "none",
    "stalks": THREE_STALKS,
}
BLACK = {
    "stalk": (56, 48, 58), "dark": (22, 18, 26), "light": (116, 104, 122),
    "leaf": (88, 164, 70), "leaf_length": 25, "shape": "plain", "extra": "none",
    "stalks": THREE_STALKS,
}
SNOWY = {
    "stalk": (112, 160, 130), "dark": (66, 108, 90), "light": (172, 206, 182),
    "leaf": (72, 124, 104), "leaf_length": 25, "shape": "plain", "extra": "snow",
    "stalks": THREE_STALKS,
}
MOONLIT = {
    "stalk": (232, 240, 214), "dark": (150, 176, 190), "light": (255, 255, 244),
    "leaf": (190, 224, 220), "leaf_length": 24, "shape": "plain", "extra": "glow",
    "stalks": THREE_STALKS,
}

# ---------- Scenes ----------
# sky_top, sky_low: sky colors, light: color of the sun or moon (None: hidden)
# hill, sand, line (raked lines), roof, wall, rock, moss: colors of the garden
# tray: frame of the board, stone and used: garden stones before and after a step
# falling: "none", "petal", "leaf", "snow" or "firefly", with its color
# weather: "clear", "mist", "rain", "snow" or "night"

MORNING = {
    "sky_top": (190, 222, 232), "sky_low": (253, 240, 216), "light": (255, 246, 214),
    "hill": (170, 200, 176), "sand": (240, 230, 206), "line": (222, 208, 178),
    "roof": (92, 104, 116), "wall": (236, 222, 196), "rock": (158, 156, 148),
    "moss": (134, 172, 92), "tray": (196, 178, 146),
    "stone": (247, 242, 230), "used": (216, 228, 184),
    "falling": "none", "falling_color": None, "weather": "clear",
}
DAY = {
    "sky_top": (142, 200, 232), "sky_low": (224, 242, 244), "light": (255, 252, 232),
    "hill": (140, 186, 146), "sand": (240, 232, 212), "line": (220, 208, 182),
    "roof": (76, 92, 108), "wall": (240, 228, 204), "rock": (152, 154, 152),
    "moss": (112, 160, 82), "tray": (184, 168, 140),
    "stone": (246, 243, 235), "used": (212, 226, 184),
    "falling": "none", "falling_color": None, "weather": "clear",
}
SUNNY = {
    "sky_top": (134, 198, 226), "sky_low": (255, 236, 180), "light": (255, 220, 110),
    "hill": (178, 196, 112), "sand": (248, 230, 184), "line": (230, 206, 148),
    "roof": (112, 88, 76), "wall": (250, 232, 192), "rock": (170, 158, 136),
    "moss": (146, 174, 74), "tray": (204, 172, 116),
    "stone": (253, 245, 224), "used": (222, 228, 172),
    "falling": "none", "falling_color": None, "weather": "clear",
}
SPRING = {
    "sky_top": (184, 214, 238), "sky_low": (254, 230, 232), "light": (255, 248, 240),
    "hill": (178, 206, 170), "sand": (244, 232, 220), "line": (226, 208, 196),
    "roof": (98, 92, 112), "wall": (246, 228, 216), "rock": (164, 156, 156),
    "moss": (140, 180, 104), "tray": (202, 172, 162),
    "stone": (250, 243, 238), "used": (220, 229, 190),
    "falling": "petal", "falling_color": (248, 178, 196), "weather": "clear",
}
MIST = {
    "sky_top": (184, 198, 208), "sky_low": (222, 228, 230), "light": None,
    "hill": (168, 186, 190), "sand": (222, 222, 214), "line": (202, 204, 196),
    "roof": (110, 122, 134), "wall": (212, 212, 206), "rock": (146, 152, 154),
    "moss": (126, 152, 118), "tray": (162, 168, 168),
    "stone": (238, 240, 238), "used": (204, 218, 186),
    "falling": "none", "falling_color": None, "weather": "mist",
}
AFTER_RAIN = {
    "sky_top": (138, 170, 188), "sky_low": (212, 230, 226), "light": (250, 250, 236),
    "hill": (112, 162, 138), "sand": (214, 202, 178), "line": (194, 180, 154),
    "roof": (64, 80, 96), "wall": (220, 208, 184), "rock": (122, 130, 132),
    "moss": (92, 156, 84), "tray": (150, 138, 120),
    "stone": (234, 234, 226), "used": (198, 218, 176),
    "falling": "none", "falling_color": None, "weather": "rain",
}
AUTUMN = {
    "sky_top": (168, 200, 214), "sky_low": (252, 226, 188), "light": (255, 236, 196),
    "hill": (214, 156, 96), "sand": (242, 224, 190), "line": (222, 198, 158),
    "roof": (100, 78, 72), "wall": (244, 222, 184), "rock": (160, 148, 138),
    "moss": (166, 160, 78), "tray": (190, 146, 104),
    "stone": (250, 241, 224), "used": (222, 224, 174),
    "falling": "leaf", "falling_color": (222, 110, 52), "weather": "clear",
}
SUNSET = {
    "sky_top": (126, 112, 164), "sky_low": (255, 178, 124), "light": (255, 214, 140),
    "hill": (150, 108, 126), "sand": (238, 204, 172), "line": (218, 178, 146),
    "roof": (78, 60, 80), "wall": (238, 196, 156), "rock": (138, 122, 128),
    "moss": (134, 142, 84), "tray": (170, 124, 108),
    "stone": (251, 235, 218), "used": (220, 220, 170),
    "falling": "none", "falling_color": None, "weather": "clear",
}
WINTER = {
    "sky_top": (180, 198, 218), "sky_low": (234, 240, 246), "light": None,
    "hill": (208, 220, 230), "sand": (240, 244, 248), "line": (214, 224, 234),
    "roof": (92, 104, 124), "wall": (222, 216, 210), "rock": (146, 154, 166),
    "moss": (250, 252, 255), "tray": (160, 176, 194),
    "stone": (250, 252, 254), "used": (208, 226, 192),
    "falling": "snow", "falling_color": (255, 255, 255), "weather": "snow",
}
NIGHT = {
    "sky_top": (28, 34, 70), "sky_low": (78, 92, 136), "light": (250, 246, 220),
    "hill": (48, 62, 98), "sand": (118, 126, 156), "line": (100, 108, 140),
    "roof": (36, 40, 66), "wall": (126, 118, 130), "rock": (82, 90, 116),
    "moss": (72, 106, 96), "tray": (62, 70, 106),
    "stone": (148, 156, 190), "used": (150, 180, 152),
    "falling": "firefly", "falling_color": (236, 246, 160), "weather": "night",
}
FAMILY_DAY = {
    "sky_top": (164, 206, 214), "sky_low": (255, 238, 198), "light": (255, 236, 178),
    "hill": (172, 196, 134), "sand": (244, 230, 196), "line": (226, 208, 166),
    "roof": (98, 88, 88), "wall": (246, 230, 196), "rock": (164, 156, 142),
    "moss": (138, 172, 84), "tray": (200, 176, 130),
    "stone": (250, 243, 228), "used": (218, 228, 180),
    "falling": "leaf", "falling_color": (142, 178, 76), "weather": "clear",
}

# One garden for every level: (bamboo, scene)
GARDENS = [
    (FRESH, MORNING),
    (CLASSIC, DAY),
    (GOLDEN, SUNNY),
    (STRIPED, SPRING),
    (MISTY, MIST),
    (SWOLLEN, AFTER_RAIN),
    (CRIMSON, AUTUMN),
    (BLACK, SUNSET),
    (SNOWY, WINTER),
    (MOONLIT, NIGHT),
]

# Where things stand on each screen. Things are (x, y of the ground, size).
LAYOUTS = {
    "menu": {
        "horizon": 385, "light": (560, 160), "temple": (672, 400, 1.6),
        "lantern": (520, 640, 1.15),
        "rocks": [(905, 668, 1.0), (55, 690, 0.9)],
        "bamboo": [(14, 14), (46, 11), (906, 12), (940, 15)],
    },
    "game": {
        "horizon": 235, "light": (128, 74), "temple": (852, 250, 0.95), "lantern": (142, 590, 1.1),
        "rocks": [(846, 610, 1.1), (60, 668, 0.75)],
        "bamboo": [(20, 15), (56, 12), (90, 10), (912, 12), (942, 15)],
    },
    "ending": {
        "horizon": 400, "light": (128, 74), "temple": None, "lantern": (868, 600, 1.2),
        "rocks": [(92, 612, 1.1)],
        "bamboo": [],
    },
}
