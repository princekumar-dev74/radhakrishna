
import turtle as tu
from svgpathtools import svg2paths2
from tqdm import tqdm
import random

class SketchFromSVG:
    def __init__(self, path, scale=350):
        self.path = path
        self.scale = scale

    def hex_to_rgb(self, string):
        if not string:
            return (0, 0, 0)

        string = string.strip()

        if string.startswith('#'):
            if len(string) == 7:
                r = string[1:3]
                g = string[3:5]
                b = string[5:7]
            elif len(string) == 4:
                r = string[1]*2
                g = string[2]*2
                b = string[3]*2
            else:
                return (0, 0, 0)
        else:
            return (0, 0, 0)

        return int(r, 16)/255, int(g, 16)/255, int(b, 16)/255

    def is_border(self, points):
        xs = [p[0] for p in points]
        ys = [p[1] for p in points]

        width = max(xs) - min(xs)
        height = max(ys) - min(ys)

        return width > self.width * 0.9 and height > self.height * 0.9

    def load_svg(self):
        print("Loading SVG...")
        paths, attributes, svg_att = svg2paths2(self.path)

        self.width = float(svg_att.get("width", "1000").replace("px", ""))
        self.height = float(svg_att.get("height", "1000").replace("px", ""))

        result = []

        for path, attr in tqdm(zip(paths, attributes), total=len(paths)):
            try:
                color_str = attr.get('fill') or attr.get('stroke') or "#000000"
                color = self.hex_to_rgb(color_str)

                n = max(len(path) * 2, 60)

                points = [
                    (float(p.real), float(p.imag))
                    for p in (path.point(i / n) for i in range(n + 1))
                ]

                if self.is_border(points):
                    continue

                result.append((points, color))

            except:
                continue

        print("SVG Loaded (Clean) ✅")
        return result

    def move_to(self, x, y):
        self.pen.penup()
        self.pen.goto(x, y)
        self.pen.pendown()

    # ⭐ UPDATED → Dense + pre-rendered stars
    def draw_stars(self):
        star = tu.Turtle()
        star.hideturtle()
        star.speed(0)
        star.penup()

        tu.tracer(0, 0)  # draw instantly (no animation)

        for _ in range(3500):  # 🔥 more dense
            x = random.randint(-1080, 1280)
            y = random.randint(-1280, 1280)

            star.goto(x, y)

            size = random.choice([1, 1, 2, 2, 3])
            brightness = random.choice([
                "#ffffff", "#e6e6ff", "#ccccff", "#99bbff"
            ])

            star.dot(size * 2, brightness)

        tu.update()  # show all stars instantly

    def draw(self):
        coordinates = self.load_svg()

        screen = tu.Screen()
        screen.bgcolor("black")
        screen.setup(width=550, height=550)

        # ⭐ stars appear instantly BEFORE drawing
        self.draw_stars()

        self.pen = tu.Turtle()
        self.pen.speed(0)

        # 🖱️ cursor
        self.pen.shape("arrow")
        self.pen.color("white")
        self.pen.shapesize(0.5, 0.8)
        self.pen.showturtle()
        self.pen.setheading(45)

        tu.tracer(0, 0)

        count = 0

        for path, color in coordinates:

            xs = [p[0] for p in path]
            ys = [p[1] for p in path]

            width = max(xs) - min(xs)
            height = max(ys) - min(ys)

            center_y = (max(ys) + min(ys)) / 2

            avg_y = sum(ys) / len(ys)
            deviation = sum(abs(y - avg_y) for y in ys) / len(ys)

            if (
                deviation < 6
                and width > self.width * 0.1
                and (self.height * 0.2 < center_y < self.height * 0.8)
            ):
                self.pen.pencolor("black")
            else:
                self.pen.pencolor("#4169E1")  # 💙 royal blue

            self.pen.pensize(2)

            first = True

            for coord in path:
                x = (coord[0] / self.width) * self.scale - self.scale / 2
                y = -(coord[1] / self.height) * self.scale + self.scale / 2

                if first:
                    self.move_to(x, y)
                    first = False
                else:
                    self.pen.goto(x, y)

                count += 1
                if count % 20 == 0:
                    tu.update()

        tu.update()
        tu.done()


# ▶️ RUN
drawer = SketchFromSVG("radhaKrishna.svg", scale=400)
drawer.draw()

