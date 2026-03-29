import argparse, math

CHARS = " .:-=+*#%@"

def gradient(width=80, height=20, pattern="horizontal"):
    grid = []
    for y in range(height):
        row = ""
        for x in range(width):
            if pattern == "horizontal": v = x / width
            elif pattern == "vertical": v = y / height
            elif pattern == "diagonal": v = (x + y) / (width + height)
            elif pattern == "radial":
                cx, cy = width/2, height/2
                d = math.sqrt((x-cx)**2 + (y-cy)**2)
                max_d = math.sqrt(cx**2 + cy**2)
                v = d / max_d
            elif pattern == "sine":
                v = (math.sin(x*0.2) * math.cos(y*0.3) + 1) / 2
            elif pattern == "checker":
                v = 1.0 if (x//4 + y//2) % 2 == 0 else 0.0
            else: v = 0.5
            row += CHARS[min(int(v * (len(CHARS)-1)), len(CHARS)-1)]
        grid.append(row)
    return grid

def circle(cx, cy, r, width=60, height=30):
    grid = []
    for y in range(height):
        row = ""
        for x in range(width):
            dx = (x - cx) / (r * 2)
            dy = (y - cy) / r
            d = math.sqrt(dx*dx + dy*dy)
            if d < 1.0:
                v = 1.0 - d
                row += CHARS[min(int(v * (len(CHARS)-1)), len(CHARS)-1)]
            else:
                row += " "
        grid.append(row)
    return grid

def main():
    p = argparse.ArgumentParser(description="ASCII art patterns")
    p.add_argument("pattern", choices=["horizontal","vertical","diagonal","radial","sine","checker","circle","text"])
    p.add_argument("-w", "--width", type=int, default=60)
    p.add_argument("-H", "--height", type=int, default=20)
    p.add_argument("-t", "--text", default="HELLO")
    args = p.parse_args()
    if args.pattern == "circle":
        grid = circle(args.width//2, args.height//2, min(args.width//4, args.height//2), args.width, args.height)
    else:
        grid = gradient(args.width, args.height, args.pattern)
    for row in grid: print(row)

if __name__ == "__main__":
    main()
