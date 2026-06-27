from manim import *

class circle(Scene):
    def construct(self):
        c = Circle(radius = 0.75, stroke_width = 10, color = RED, fill_opacity = 0.3)
        r = SurroundingRectangle(c, color = BLUE, corner_radius = 0.05)
        t = Text("Your Mom").next_to(r, UP, buff = 0.5)

        self.play(Write(c), Write(r), Write(t))

        cr = VGroup(c, r)
        
        self.play(t.animate.move_to([-4,0,0]), cr.animate.move_to([4,0,0]))   

        arrow = always_redraw(lambda: Line(buff = 0.4, start= cr.get_left(), end= t.get_right()).add_tip(tip_shape=StealthTip).add_tip(tip_shape=StealthTip, at_start= True))

        self.play(Write(arrow))   
        
        self.play(Indicate(t, 1.3, color = ORANGE))
        self.play(Rotate(r, angle = PI / 2), ScaleInPlace(c, 1.75))
        self.play(cr.animate.move_to([0,0,0]))

        self.play(FadeOut(arrow), FadeOut(t), run_time = 0.25)
        self.play(ShrinkToCenter(r), ScaleInPlace(c, 30))
        
        self.play(FadeOut(c))

        self.wait()