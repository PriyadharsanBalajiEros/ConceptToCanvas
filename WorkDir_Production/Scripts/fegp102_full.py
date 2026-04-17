# NARRATION: Topic: fegp102.pdf Topic 1. In this chapter, we will explore some of the most basic ideas of geometry including points, lines, rays, line segments and angles. These ideas form the building blocks of plane geometry, and will help us in understanding more advanced topics in geometry such as the construction and analysis of different shapes.. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp102.pdf Topic 2. Mark a dot on the paper with a sharp tip of a pencil. The sharper the tip, the thinner will be the dot. This tiny dot will give you an idea of a point.. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp102.pdf Topic 3. If you mark three points on a piece of paper, you may be required to distinguish these three points. For this purpose, each of the three points may be denoted by a single capital letter such as. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp102.pdf Topic 4. Z, P and T. These points are read as Point Z, Point P and Point T. Of course, the dots represent precise locations and must be imagined to be invisibly thin.. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp102.pdf Topic 5. Fold a piece of paper and unfold it. Do you see a crease? This gives the idea of a line segment.. Common misconception: Students may rush the concept and miss why each step follows.
from manim import *
import textwrap
config.background_color = BLACK

class MainScene(Scene):
    def wrap_text(self, text, width=50):
        return '\n'.join(textwrap.wrap(text, width=width))

    def construct(self):
        # --- Subtopic 1: fegp102.pdf Topic 1 ---
        title_0 = Text("fegp102.pdf Topic 1", color=WHITE, weight=BOLD, font_size=44)
        title_0.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_0))

        body_text_0 = self.wrap_text("In this chapter, we will explore some of the most basic ideas of geometry including points, lines, rays, line segments and angles. These ideas form the building blocks of plane geometry, and will help us in understanding more advanced topics in geometry such as the construction and analysis of different shapes.", width=60)
        content_0 = Paragraph(body_text_0, font_size=30, line_spacing=1.2, alignment='left')
        content_0.next_to(title_0, DOWN, buff=0.8)
        self.play(Write(content_0))
        self.wait(2)

        eq_text_0 = self.wrap_text("Key Principle Summary", width=70)
        eq_0 = Paragraph(eq_text_0, color=YELLOW, font_size=28, alignment='left')
        eq_0.next_to(content_0, DOWN, buff=0.6)
        self.play(FadeIn(eq_0))
        self.wait(1)
        m_text_0 = self.wrap_text("Misconception: Students may rush the concept and miss why each step follows.", width=60)
        misc_0 = Paragraph(m_text_0, color=RED_B, font_size=28, alignment='left')
        misc_0.next_to(eq_0, DOWN, buff=0.6)
        self.play(Write(misc_0))
        self.wait(2)
        self.wait(3)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)
        # --- Subtopic 2: fegp102.pdf Topic 2 ---
        title_1 = Text("fegp102.pdf Topic 2", color=WHITE, weight=BOLD, font_size=44)
        title_1.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_1))

        body_text_1 = self.wrap_text("Mark a dot on the paper with a sharp tip of a pencil. The sharper the tip, the thinner will be the dot. This tiny dot will give you an idea of a point.", width=60)
        content_1 = Paragraph(body_text_1, font_size=30, line_spacing=1.2, alignment='left')
        content_1.next_to(title_1, DOWN, buff=0.8)
        self.play(Write(content_1))
        self.wait(2)

        m_text_1 = self.wrap_text("Misconception: Students may rush the concept and miss why each step follows.", width=60)
        misc_1 = Paragraph(m_text_1, color=RED_B, font_size=28, alignment='left')
        misc_1.next_to(content_1, DOWN, buff=0.6)
        self.play(Write(misc_1))
        self.wait(2)
        self.wait(3)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)
        # --- Subtopic 3: fegp102.pdf Topic 3 ---
        title_2 = Text("fegp102.pdf Topic 3", color=WHITE, weight=BOLD, font_size=44)
        title_2.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_2))

        body_text_2 = self.wrap_text("If you mark three points on a piece of paper, you may be required to distinguish these three points. For this purpose, each of the three points may be denoted by a single capital letter such as", width=60)
        content_2 = Paragraph(body_text_2, font_size=30, line_spacing=1.2, alignment='left')
        content_2.next_to(title_2, DOWN, buff=0.8)
        self.play(Write(content_2))
        self.wait(2)

        m_text_2 = self.wrap_text("Misconception: Students may rush the concept and miss why each step follows.", width=60)
        misc_2 = Paragraph(m_text_2, color=RED_B, font_size=28, alignment='left')
        misc_2.next_to(content_2, DOWN, buff=0.6)
        self.play(Write(misc_2))
        self.wait(2)
        self.wait(3)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)
        # --- Subtopic 4: fegp102.pdf Topic 4 ---
        title_3 = Text("fegp102.pdf Topic 4", color=WHITE, weight=BOLD, font_size=44)
        title_3.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_3))

        body_text_3 = self.wrap_text("Z, P and T. These points are read as Point Z, Point P and Point T. Of course, the dots represent precise locations and must be imagined to be invisibly thin.", width=60)
        content_3 = Paragraph(body_text_3, font_size=30, line_spacing=1.2, alignment='left')
        content_3.next_to(title_3, DOWN, buff=0.8)
        self.play(Write(content_3))
        self.wait(2)

        m_text_3 = self.wrap_text("Misconception: Students may rush the concept and miss why each step follows.", width=60)
        misc_3 = Paragraph(m_text_3, color=RED_B, font_size=28, alignment='left')
        misc_3.next_to(content_3, DOWN, buff=0.6)
        self.play(Write(misc_3))
        self.wait(2)
        self.wait(3)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)
        # --- Subtopic 5: fegp102.pdf Topic 5 ---
        title_4 = Text("fegp102.pdf Topic 5", color=WHITE, weight=BOLD, font_size=44)
        title_4.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_4))

        body_text_4 = self.wrap_text("Fold a piece of paper and unfold it. Do you see a crease? This gives the idea of a line segment.", width=60)
        content_4 = Paragraph(body_text_4, font_size=30, line_spacing=1.2, alignment='left')
        content_4.next_to(title_4, DOWN, buff=0.8)
        self.play(Write(content_4))
        self.wait(2)

        m_text_4 = self.wrap_text("Misconception: Students may rush the concept and miss why each step follows.", width=60)
        misc_4 = Paragraph(m_text_4, color=RED_B, font_size=28, alignment='left')
        misc_4.next_to(content_4, DOWN, buff=0.6)
        self.play(Write(misc_4))
        self.wait(2)
        self.wait(3)