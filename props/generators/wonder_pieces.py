"""Irregular ten-piece cut of the Wonder Map (640 x 480). Pieces are numbered 1 to 10 in reading order.
Three bands of 3, 4 and 3 pieces; band boundaries and dividers are jagged and slanted, and the brick pattern does not line up between bands.
A seed is searched so that every dot and Baldur's Gate sit well clear of every cut, and Baldur's Gate and the Horn dot land in different pieces."""
import math, random

W, H = 640, 480
COUNTS = [3, 4, 3]
DOTS = {'horn': (265, 80), 'vial': (70, 205), 'song': (359, 384), 'seed': (194, 450), 'hammer': (554, 259), 'star': (430, 14)}
BG = (178, 266)


def wobble(y0, rnd, step=8):
    ph1, ph2, ph3 = rnd.uniform(0, 6.28), rnd.uniform(0, 6.28), rnd.uniform(0, 6.28)
    xs = list(range(0, W, step)) + [W]
    return [(x, y0 + 15 * math.sin(x / 61 + ph1) + 6 * math.sin(x / 24 + ph2) + 3 * math.sin(x / 9 + ph3) + rnd.uniform(-2.5, 2.5)) for x in xs]


def y_on(B, x):
    for (x0, y0), (x1, y1) in zip(B, B[1:]):
        if x0 <= x <= x1:
            return y0 if x1 == x0 else y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return B[-1][1]


def seg(B, xa, xb):
    """points of B from x=xa to x=xb (either order), including interpolated ends"""
    rev = xa > xb
    a, b = (xb, xa) if rev else (xa, xb)
    pts = [(a, y_on(B, a))] + [p for p in B if a < p[0] < b] + [(b, y_on(B, b))]
    return pts[::-1] if rev else pts


def jag(p0, p1, rnd, amp=6.0, step=11.0):
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    n = max(3, int(L / step))
    nx, ny = -(p1[1] - p0[1]) / L, (p1[0] - p0[0]) / L
    pts = []
    for i in range(n + 1):
        t = i / n
        off = 0 if i in (0, n) else rnd.uniform(-amp, amp)
        pts.append((p0[0] + (p1[0] - p0[0]) * t + nx * off, p0[1] + (p1[1] - p0[1]) * t + ny * off))
    return pts


def build(seed):
    rnd = random.Random(seed)
    bounds = [[(0, 0), (W, 0)], wobble(H * 0.31, rnd), wobble(H * 0.68, rnd), [(0, H), (W, H)]]
    divs, pieces = [], []
    for k, n in enumerate(COUNTS):
        Bt, Bb = bounds[k], bounds[k + 1]
        ds = []
        for i in range(1, n):
            x = W * i / n + rnd.uniform(-34, 34)
            x2 = x + rnd.uniform(-32, 32)
            ds.append(jag((x, y_on(Bt, x)), (x2, y_on(Bb, x2)), rnd))
        divs += ds
        for j in range(n):
            L = ds[j - 1] if j > 0 else None
            R = ds[j] if j < n - 1 else None
            xtl, xbl = (L[0][0], L[-1][0]) if L else (0, 0)
            xtr, xbr = (R[0][0], R[-1][0]) if R else (W, W)
            poly = seg(Bt, xtl, xtr) + (R if R else [(W, y_on(Bt, W)), (W, y_on(Bb, W))])[1 if R else 1:] + seg(Bb, xbr, xbl)[1:]
            poly += (L[::-1][1:-1] if L else [])
            pieces.append(poly)
    cuts = [bounds[1], bounds[2]] + divs
    return pieces, cuts


def inside(pt, poly):
    x, y = pt; c = False
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0:
            c = not c
    return c


def clear(pt, cuts):
    best = 1e9
    for pl in cuts:
        for (x0, y0), (x1, y1) in zip(pl, pl[1:]):
            dx, dy = x1 - x0, y1 - y0
            t = 0 if dx == dy == 0 else max(0, min(1, ((pt[0] - x0) * dx + (pt[1] - y0) * dy) / (dx * dx + dy * dy)))
            best = min(best, math.hypot(pt[0] - x0 - t * dx, pt[1] - y0 - t * dy))
    return best


def area(poly):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]))) / 2


def find():
    for seed in range(1, 6000):
        pieces, cuts = build(seed)
        if min(area(p) for p in pieces) < 11000 or max(area(p) for p in pieces) > 42000:
            continue
        pts = list(DOTS.values()) + [BG]
        if min(clear(p, cuts) for p in pts if p != DOTS['star']) < 17:
            continue
        if clear(DOTS['star'], cuts[:2] + cuts[2:]) < 13:
            continue
        where = {k: next((i for i, pl in enumerate(pieces) if inside(v, pl)), None) for k, v in DOTS.items()}
        bg = next((i for i, pl in enumerate(pieces) if inside(BG, pl)), None)
        occ = [v for v in where.values()] + [bg]
        if None in occ or len(set(occ)) != len(occ):
            continue
        return seed, pieces, cuts, where, bg
    raise SystemExit('no seed')


SEED, PIECES, CUTS, WHERE, BG_PIECE = find()
CODES = [str(i + 1) for i in range(len(PIECES))]
HORN_PIECE = WHERE['horn']
S3 = [CODES[BG_PIECE], CODES[HORN_PIECE]]  # Session 3 reveal: home, and the dark ring in the north


def d_of(pts):
    return 'M ' + ' L '.join('%.1f %.1f' % p for p in pts) + ' Z'


def anchor(poly):
    """a label spot inside the piece, near its top left"""
    xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
    for dy in (16, 26, 38, 52):
        for dx in (10, 22, 38, 60):
            pt = (min(xs) + dx, min(ys) + dy)
            if inside(pt, poly) and inside((pt[0] + 14, pt[1] - 8), poly):
                return pt
    return (sum(xs) / len(xs), sum(ys) / len(ys))


if __name__ == '__main__':
    print('seed', SEED, 'where', WHERE, 'bg', BG_PIECE, 'S3', S3, 'areas', [int(area(p)) for p in PIECES])
