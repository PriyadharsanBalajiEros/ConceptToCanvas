# NARRATION: Topic: fegp110.pdf Topic 1. More and more numbers! Recall that the very first numbers we learned about in the study of mathematics were the counting numbers 1, 2, 3, 4, ... Then we learned that there are even more numbers! For example, there is the number 0 (zero), representing nothing, which comes before 1.. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp110.pdf Topic 2. However, this is actually only a number ray, in the language we learned earlier in geometry; this ray starts at 0 and goes forever to the right. Do there exist numbers to the left of 0, so that this number ray can be completed to a true number line? That is what we will investigate in this chapter!. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp110.pdf Topic 3. Children flock to Belas ice cream factory to see and taste her tasty ice cream. To make it even more fun for them, Bela purchased a multistoried building and filled it with attractions. She named it Belas Building of Fun.. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp110.pdf Topic 4. Observe that some of the floors in the Building of Fun are below the ground. What are the shops that you find on these floors? What is there on the ground floor?. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp110.pdf Topic 5. A lift is used to go up and down between the floors. It has two buttons: + to go up and to go down. Can you spot the lift?. Common misconception: Students may rush the concept and miss why each step follows.
from manim import *
import textwrap
config.background_color = BLACK

class MainScene(Scene):
    def wrap_text(self, text, width=50):
        return '\n'.join(textwrap.wrap(text, width=width))

    def construct(self):
        # --- Subtopic 1: fegp110.pdf Topic 1 ---
        title_0 = Text("fegp110.pdf Topic 1", color=WHITE, weight=BOLD, font_size=44)
        title_0.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_0))

        body_text_0 = self.wrap_text("More and more numbers! Recall that the very first numbers we learned about in the study of mathematics were the counting numbers 1, 2, 3, 4, ... Then we learned that there are even more numbers! For example, there is the number 0 (zero), representing nothing, which comes before 1.", width=60)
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
        # --- Subtopic 2: fegp110.pdf Topic 2 ---
        title_1 = Text("fegp110.pdf Topic 2", color=WHITE, weight=BOLD, font_size=44)
        title_1.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_1))

        body_text_1 = self.wrap_text("However, this is actually only a number ray, in the language we learned earlier in geometry; this ray starts at 0 and goes forever to the right. Do there exist numbers to the left of 0, so that this number ray can be completed to a true number line? That is what we will investigate in this chapter!", width=60)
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
        # --- Subtopic 3: fegp110.pdf Topic 3 ---
        title_2 = Text("fegp110.pdf Topic 3", color=WHITE, weight=BOLD, font_size=44)
        title_2.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_2))

        body_text_2 = self.wrap_text("Children flock to Belas ice cream factory to see and taste her tasty ice cream. To make it even more fun for them, Bela purchased a multistoried building and filled it with attractions. She named it Belas Building of Fun.", width=60)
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
        # --- Subtopic 4: fegp110.pdf Topic 4 ---
        title_3 = Text("fegp110.pdf Topic 4", color=WHITE, weight=BOLD, font_size=44)
        title_3.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_3))

        body_text_3 = self.wrap_text("Observe that some of the floors in the Building of Fun are below the ground. What are the shops that you find on these floors? What is there on the ground floor?", width=60)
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
        # --- Subtopic 5: fegp110.pdf Topic 5 ---
        title_4 = Text("fegp110.pdf Topic 5", color=WHITE, weight=BOLD, font_size=44)
        title_4.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_4))

        body_text_4 = self.wrap_text("A lift is used to go up and down between the floors. It has two buttons: + to go up and to go down. Can you spot the lift?", width=60)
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