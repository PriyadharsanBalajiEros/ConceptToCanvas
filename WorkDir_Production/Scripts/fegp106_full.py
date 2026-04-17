# NARRATION: Topic: fegp106.pdf Topic 1. Do you remember what the perimeter of a closed plane figure is? Let us refresh our understanding! The perimeter of any closed plane figure is the distance covered along its boundary when you go around it once.. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp106.pdf Topic 2. Perimeter of a rectangle Consider a rectangle ABCD whose length and breadth are 12 cm and 8 cm, respectively. What is its perimeter? Perimeter of the rectangle = Sum of the lengths of its four sides. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp106.pdf Topic 3. = 2 AB + 2 BC = 2 (AB + BC) = 2 (12 cm + 8 cm) = 2 (20 cm) = 40 cm. From this example, we see that Perimeter of a rectangle = length + breadth + length + breadth. Perimeter of a rectangle = 2 (length + breadth).. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp106.pdf Topic 4. Perimeter of a square Debojeet wants to put coloured tape all around a square photo frame of side 1m as shown. What will be the length of the coloured tape he requires? Since Debojeet wants to put the coloured tape all around the square photo frame, he needs to find the perimeter of the photo frame.. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp106.pdf Topic 5. Perimeter of a triangle Consider a triangle having three given sides of lengths 4 cm, 5 cm and 7 cm. Find its perimeter. Perimeter of the triangle = 4 cm + 5 cm + 7 cm = 16 cm.. Common misconception: Students may rush the concept and miss why each step follows.
from manim import *
import textwrap
config.background_color = BLACK

class MainScene(Scene):
    def wrap_text(self, text, width=50):
        return '\n'.join(textwrap.wrap(text, width=width))

    def construct(self):
        # --- Subtopic 1: fegp106.pdf Topic 1 ---
        title_0 = Text("fegp106.pdf Topic 1", color=WHITE, weight=BOLD, font_size=44)
        title_0.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_0))

        body_text_0 = self.wrap_text("Do you remember what the perimeter of a closed plane figure is? Let us refresh our understanding! The perimeter of any closed plane figure is the distance covered along its boundary when you go around it once.", width=60)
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
        # --- Subtopic 2: fegp106.pdf Topic 2 ---
        title_1 = Text("fegp106.pdf Topic 2", color=WHITE, weight=BOLD, font_size=44)
        title_1.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_1))

        body_text_1 = self.wrap_text("Perimeter of a rectangle Consider a rectangle ABCD whose length and breadth are 12 cm and 8 cm, respectively. What is its perimeter? Perimeter of the rectangle = Sum of the lengths of its four sides", width=60)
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
        # --- Subtopic 3: fegp106.pdf Topic 3 ---
        title_2 = Text("fegp106.pdf Topic 3", color=WHITE, weight=BOLD, font_size=44)
        title_2.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_2))

        body_text_2 = self.wrap_text("= 2 AB + 2 BC = 2 (AB + BC) = 2 (12 cm + 8 cm) = 2 (20 cm) = 40 cm. From this example, we see that Perimeter of a rectangle = length + breadth + length + breadth. Perimeter of a rectangle = 2 (length + breadth).", width=60)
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
        # --- Subtopic 4: fegp106.pdf Topic 4 ---
        title_3 = Text("fegp106.pdf Topic 4", color=WHITE, weight=BOLD, font_size=44)
        title_3.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_3))

        body_text_3 = self.wrap_text("Perimeter of a square Debojeet wants to put coloured tape all around a square photo frame of side 1m as shown. What will be the length of the coloured tape he requires? Since Debojeet wants to put the coloured tape all around the square photo frame, he needs to find the perimeter of the photo frame.", width=60)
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
        # --- Subtopic 5: fegp106.pdf Topic 5 ---
        title_4 = Text("fegp106.pdf Topic 5", color=WHITE, weight=BOLD, font_size=44)
        title_4.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_4))

        body_text_4 = self.wrap_text("Perimeter of a triangle Consider a triangle having three given sides of lengths 4 cm, 5 cm and 7 cm. Find its perimeter. Perimeter of the triangle = 4 cm + 5 cm + 7 cm = 16 cm.", width=60)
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