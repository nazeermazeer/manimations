from manim import *

class demo(Scene):
    def construct(self):
        self.add(NumberPlane())

        s = RoundedRectangle(fill_opacity = 0.2, color=RED, corner_radius=0.5)
        t = Triangle(fill_opacity = 0.2, color = BLUE).scale(2)
        self.add(s)
        self.wait(1)
        self.play(Transform(s, t), run_time = 3)
        self.wait(2)