from manim import *
class showinfo(Scene):
    def construct(self):
        textone = Text("Every other\n Wednesday\n In S256\nNext Meet:\n March 11th\nJoin Now!", font="Consolas", weight=HEAVY)
        self.play(Write(textone))
        self.wait(2)