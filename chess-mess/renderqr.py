from manim import *
import qrcode

class RenderQR(Scene):
    def construct(self):
        data = "https://docs.google.com/forms/d/e/1FAIpQLSf1fcrjry5gnid6pjPmQPnjDw3PF6D0dUCF5aKikTHk4hSNow/viewform?pli=1"
        qr = qrcode.QRCode(version=1, box_size=10, border=2)
        qr.add_data(data)
        qr.make(fit=True)
        matrix = qr.get_matrix()

        squares = VGroup()
        for r, row in enumerate(matrix):
            for c, col in enumerate(row):
                sq = Square(side_length=0.15)
                if col:
                    sq.set_stroke(WHITE, opacity=0.5)
                    sq.set_fill(WHITE, opacity=1)
                else:
                    sq.set_stroke(WHITE, opacity=0)
                    sq.set_fill(WHITE, opacity=0)
                sq.move_to(np.array([c * 0.15, -r * 0.15, 0]))
                squares.add(sq)
        squares.center()

        self.play(DrawBorderThenFill(squares))
        self.wait()