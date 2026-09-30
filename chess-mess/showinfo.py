from manim import *
class showinfo(Scene):
    def construct(self):
        textone = Text("Every other\n week\n In 2607\nNext Meet:\n October 6th\nJoin Now!", font="Consolas", weight=HEAVY)
        self.play(Write(textone))
        self.wait(2)