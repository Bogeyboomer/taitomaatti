"""Draws the Meadow and Pond tileset from spec.md. Run: python3 build.py"""
import os
import random
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "pack")
T = 16

PAL = {
    0: "#1B1A2E", 1: "#2E5E3A", 2: "#4E8F4A", 3: "#8CC46A", 4: "#5E3F28",
    5: "#8F6240", 6: "#D9B572", 7: "#24507A", 8: "#3F86B8", 9: "#A6DCEB",
    10: "#565A68", 11: "#8A8FA0", 12: "#C7CBD6", 13: "#D9476B", 14: "#F2D04B",
}
RGB = {k: tuple(int(v[i:i + 2], 16) for i in (1, 3, 5)) for k, v in PAL.items()}
CLEAR = None


def blank(fill=CLEAR):
    return [[fill] * T for _ in range(T)]


def to_image(g):
    im = Image.new("RGBA", (T, T), (0, 0, 0, 0))
    px = im.load()
    for y in range(T):
        for x in range(T):
            c = g[y][x]
            if c is not None:
                px[x, y] = RGB[c] + (255,)
    return im


def speckle(g, seed, base, marks):
    """marks: list of (colour, count). Only inside x,y 1..14."""
    rnd = random.Random(seed)
    spots = [(x, y) for y in range(1, 15) for x in range(1, 15) if g[y][x] == base]
    rnd.shuffle(spots)
    i = 0
    for colour, count in marks:
        for _ in range(count):
            x, y = spots[i]
            g[y][x] = colour
            i += 1


def grass(seed, tufts=False):
    g = blank(2)
    if tufts:
        rnd = random.Random(seed)
        placed = 0
        while placed < 3:
            x, y = rnd.randint(2, 13), rnd.randint(2, 12)
            if g[y][x] == 2 and g[y + 1][x] == 2 and g[y][x + 1] == 2:
                g[y][x] = 1
                g[y + 1][x] = 1
                g[y][x + 1] = 3
                placed += 1
    else:
        speckle(g, seed, 2, [(3, 6), (1, 3)])
    return g


def water(rows, spans, foam_rows):
    g = blank(8)
    for r in rows:
        for a, b in spans:
            for x in range(a, b + 1):
                g[r][x] = 7
    for r, (a, b) in foam_rows:
        for x in range(a, b + 1):
            g[r][x] = 9
    return g


def shore(mask_fn, seed):
    """mask_fn(x, y) -> True where water. Land is grass. Water side next to land
    gets a deep line (P7); land side next to water gets foam (P9), as in spec."""
    g = grass(seed)
    wet = [[mask_fn(x, y) for x in range(T)] for y in range(T)]
    for y in range(T):
        for x in range(T):
            if wet[y][x]:
                g[y][x] = 8
    for y in range(T):
        for x in range(T):
            if not wet[y][x]:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < T and 0 <= ny < T and wet[ny][nx]:
                        g[y][x] = 9
                        break
    # a dark grass line just behind the foam, so the bank reads at 1x
    for y in range(T):
        for x in range(T):
            if g[y][x] in (2, 3, 1) and not wet[y][x]:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < T and 0 <= ny < T and g[ny][nx] == 9 and not wet[ny][nx]:
                        g[y][x] = 1
                        break
    return g


D = 5  # water band depth, the same for edges and corners so seams meet


def path(n, e, s, w):
    """Path 8 px wide (rows/cols 4..11). Border P4, inside P5, a few P6."""
    inside = [[False] * T for _ in range(T)]
    for y in range(T):
        for x in range(T):
            core = 4 <= x <= 11 and 4 <= y <= 11
            arm = ((n and 4 <= x <= 11 and y < 4) or (s and 4 <= x <= 11 and y > 11)
                   or (w and 4 <= y <= 11 and x < 4) or (e and 4 <= y <= 11 and x > 11))
            inside[y][x] = core or arm
    g = grass(hash((n, e, s, w)) & 0xffff)
    for y in range(T):
        for x in range(T):
            if inside[y][x]:
                g[y][x] = 5
    for y in range(T):
        for x in range(T):
            if not inside[y][x]:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < T and 0 <= ny < T and not inside[ny][nx]:
                    g[y][x] = 4
                    break
    rnd = random.Random(n * 1 + e * 2 + s * 4 + w * 8)
    cells = [(x, y) for y in range(1, 15) for x in range(1, 15) if g[y][x] == 5
             and all(0 <= x + dx < T and 0 <= y + dy < T and g[y + dy][x + dx] == 5
                     for dx in (-1, 0, 1) for dy in (-1, 0, 1))]
    rnd.shuffle(cells)
    used = []
    for colour, count in ((6, 2), (4, 3)):
        k = 0
        for x, y in cells:
            if k == count:
                break
            if all(abs(x - ux) > 2 or abs(y - uy) > 2 for ux, uy in used):
                g[y][x] = colour
                used.append((x, y))
                k += 1
    return g


def outline(g):
    """Add a P0 outline around opaque pixels of a transparent prop."""
    out = [row[:] for row in g]
    for y in range(T):
        for x in range(T):
            if g[y][x] is None:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < T and 0 <= ny < T and g[ny][nx] not in (None, 0):
                        out[y][x] = 0
                        break
    return out


def disc(cx, cy, r):
    return [(x, y) for y in range(T) for x in range(T) if (x - cx) ** 2 + (y - cy) ** 2 <= r * r]


TILES = {}

# Row 1
TILES[1] = ("grass_fill_a", grass(11))
TILES[2] = ("grass_fill_b", grass(29))
TILES[3] = ("grass_fill_c", grass(47, tufts=True))
g = blank(5)
speckle(g, 5, 5, [(4, 8), (6, 3)])
TILES[4] = ("dirt_fill", g)
TILES[5] = ("water_fill_a", water([4, 11], [(2, 6), (9, 13)], [(3, (3, 4)), (10, (10, 11))]))
TILES[6] = ("water_fill_b", water([7, 14], [(4, 8), (10, 14)], [(6, (5, 6)), (13, (11, 12))]))
g = blank(11)
for i in range(5):
    g[3 + i][9 - i] = 10
    g[9 + i][12 - i] = 10
for x, y in ((3, 3), (11, 6), (5, 11)):
    g[y][x] = 12
TILES[7] = ("stone_fill", g)
g = blank(6)
speckle(g, 8, 6, [(5, 6)])
TILES[8] = ("sand_fill", g)

# Row 2: straight edges and outer corners (water on two sides)
N = lambda x, y: y < D
S = lambda x, y: y > T - 1 - D
W = lambda x, y: x < D
E = lambda x, y: x > T - 1 - D
TILES[9] = ("shore_edge_n", shore(N, 9))
TILES[10] = ("shore_edge_e", shore(E, 10))
TILES[11] = ("shore_edge_s", shore(S, 11))
TILES[12] = ("shore_edge_w", shore(W, 12))
TILES[13] = ("shore_outer_ne", shore(lambda x, y: N(x, y) or E(x, y), 13))
TILES[14] = ("shore_outer_se", shore(lambda x, y: S(x, y) or E(x, y), 14))
TILES[15] = ("shore_outer_sw", shore(lambda x, y: S(x, y) or W(x, y), 15))
TILES[16] = ("shore_outer_nw", shore(lambda x, y: N(x, y) or W(x, y), 16))

# Row 3: inner corners (water only in one corner) and paths
TILES[17] = ("shore_inner_ne", shore(lambda x, y: N(x, y) and E(x, y), 17))
TILES[18] = ("shore_inner_se", shore(lambda x, y: S(x, y) and E(x, y), 18))
TILES[19] = ("shore_inner_sw", shore(lambda x, y: S(x, y) and W(x, y), 19))
TILES[20] = ("shore_inner_nw", shore(lambda x, y: N(x, y) and W(x, y), 20))
TILES[21] = ("path_h", path(False, True, False, True))
TILES[22] = ("path_v", path(True, False, True, False))
TILES[23] = ("path_corner_ne", path(True, True, False, False))
TILES[24] = ("path_corner_nw", path(True, False, False, True))

# Row 4
TILES[25] = ("path_corner_se", path(False, True, True, False))
TILES[26] = ("path_corner_sw", path(False, False, True, True))
TILES[27] = ("path_cross", path(True, True, True, True))
g = blank(11)
for y in range(5):
    for x in range(T):
        g[y][x] = 10
for x in range(T):
    g[4][x] = 12 if x % 4 != 3 else 10
for x, y in ((3, 8), (9, 10), (13, 7)):
    g[y][x] = 12
for x in (5, 12):
    for y in range(6, 13):
        g[y][x] = 10
for x in range(T):
    g[14][x] = 0
    g[15][x] = 10
TILES[28] = ("cliff_face", g)

g = blank()
for y in range(2, 14):
    for x in range(2, 14):
        g[y][x] = 11
for y in range(2, 14):
    g[y][12] = 10
    g[y][13] = 10
for x in range(2, 14):
    g[12][x] = 10
    g[13][x] = 10
for x, y in ((3, 3), (4, 3), (3, 4)):
    g[y][x] = 12
TILES[29] = ("stone_block", outline(g))


def flower(petal, centre):
    """Three small blossoms on short stems, no outline so they stay light."""
    g = blank()
    for cx, cy, stem in ((4, 7, 5), (10, 5, 6), (8, 10, 4)):
        for y in range(cy + 1, min(cy + 1 + stem, 15)):
            g[y][cx] = 1
        g[cy + 2][cx - 1] = 3
        for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
            g[cy + dy][cx + dx] = petal
        g[cy][cx] = centre
    return g


TILES[30] = ("flower_red", flower(13, 14))
TILES[31] = ("flower_yellow", flower(14, 13))

g = blank()
for x, top in ((3, 9), (5, 6), (6, 8), (8, 5), (9, 8), (11, 6), (12, 9)):
    for y in range(top, 15):
        g[y][x] = 3 if y < top + 2 else 1
TILES[32] = ("tall_grass", g)

g = blank()
for x, y in disc(7.5, 9, 5.5):
    if y <= 14:
        g[y][x] = 1
for x, y in disc(6.8, 8, 3.8):
    if g[y][x] == 1 and y <= 12:
        g[y][x] = 2
for x, y in ((5, 6), (6, 5), (7, 5), (5, 7), (9, 7), (10, 8)):
    g[y][x] = 3
TILES[33] = ("bush", outline(g))

g = blank()
for x, y in disc(7.5, 7.5, 6.6):
    if 1 <= y <= 13:
        g[y][x] = 1
for x, y in disc(6, 6, 3.6):
    if g[y][x] == 1:
        g[y][x] = 2
for x, y in ((5, 4), (6, 4), (4, 5), (10, 9), (11, 8)):
    g[y][x] = 3 if (x, y) in ((5, 4), (6, 4), (4, 5)) else 2
for y in (14, 15):
    for x in range(6, 10):
        g[y][x] = 5 if x == 6 else 4
TILES[34] = ("tree_canopy", outline(g))

g = blank()
for y in range(0, 7):
    for x in range(6, 10):
        g[y][x] = 5 if x == 6 else 4
g[6][5] = 4
g[6][10] = 4
for x in range(4, 12):
    g[7][x] = 1
TILES[35] = ("tree_trunk", outline(g))

g = blank()
for y in range(9, 15):
    for x in range(4, 12):
        if (y, x) in ((9, 4), (9, 11), (14, 4), (14, 11)):
            continue
        g[y][x] = 10 if y >= 12 else 11
g[10][5] = 12
g[10][6] = 12
TILES[36] = ("rock_small", outline(g))

g = blank(8)
for y in range(3, 13):
    for x in range(T):
        g[y][x] = 5
for x in range(T):
    g[3][x] = 4
    g[12][x] = 4
    if x % 4 == 3:
        for y in range(4, 12):
            g[y][x] = 4
TILES[37] = ("bridge_h", g)
TILES[38] = ("bridge_v", [[g[x][y] for x in range(T)] for y in range(T)])

g = blank()
for y in range(6, 15):
    for x in (7, 8):
        g[y][x] = 4
for y in range(2, 7):
    for x in range(3, 13):
        g[y][x] = 5
for x in (5, 6, 8, 10):
    g[4][x] = 6
TILES[39] = ("sign_post", outline(g))

g = blank()
for y in range(6, 10):
    for x in range(5, 11):
        if (y == 6 and x in (5, 10)):
            continue
        g[y][x] = 13
for y in range(10, 14):
    for x in (7, 8):
        g[y][x] = 6
g[7][6] = 12
g[8][9] = 12
TILES[40] = ("mushroom_red", outline(g))

# Sample scene (spec section 3, with the lead's path fix: no dead ends)
SCENE = [
    [1, 2, 3, 22, 34, 34, 2, 3, 1, 36, 2, 1],
    [2, 1, 3, 22, 35, 35, 1, 18, 11, 11, 19, 1],
    [1, 3, 2, 22, 1, 1, 1, 10, 5, 6, 12, 1],
    [2, 2, 1, 22, 1, 1, 1, 17, 9, 9, 20, 1],
    [30, 1, 1, 22, 1, 32, 1, 1, 31, 1, 1, 1],
    [1, 1, 36, 22, 1, 1, 1, 33, 1, 1, 1, 40],
    [1, 1, 1, 23, 21, 21, 21, 21, 21, 21, 21, 26],
    [28, 28, 28, 1, 1, 1, 1, 1, 1, 1, 39, 22],
]
PROPS = {29, 30, 31, 32, 33, 34, 35, 36, 39, 40}


def main():
    os.makedirs(os.path.join(OUT, "tiles"), exist_ok=True)
    sheet = Image.new("RGBA", (8 * T, 5 * T), (0, 0, 0, 0))
    images = {}
    for n in range(1, 41):
        name, grid = TILES[n]
        im = to_image(grid)
        images[n] = im
        im.save(os.path.join(OUT, "tiles", f"tile_{n:02d}_{name}.png"))
        sheet.paste(im, (((n - 1) % 8) * T, ((n - 1) // 8) * T))
    sheet.save(os.path.join(OUT, "tileset_sheet.png"))
    scene = Image.new("RGBA", (12 * T, 8 * T), (0, 0, 0, 0))
    for y, row in enumerate(SCENE):
        for x, n in enumerate(row):
            if n in PROPS:
                scene.paste(images[1], (x * T, y * T))
                scene.alpha_composite(images[n], (x * T, y * T))
            else:
                scene.paste(images[n], (x * T, y * T))
    scene.resize((12 * T * 4, 8 * T * 4), Image.NEAREST).save(os.path.join(OUT, "preview.png"))
    sheet.resize((8 * T * 6, 5 * T * 6), Image.NEAREST).save(os.path.join(HERE, "sheet_6x_review.png"))


if __name__ == "__main__":
    main()
