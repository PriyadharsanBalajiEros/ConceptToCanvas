# NARRATION: Topic: fegp101.pdf Topic 1. Mathematics is, in large part, the search for patterns, and for the explanations as to why those patterns exist. Such patterns indeed exist all around usin nature, in our homes and schools, and in the motion of the sun, moon, and stars. They occur in everything that we do and see, from shopping and cooking, to throwing a ball and playing games, to understanding weather patterns and using technology.. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp101.pdf Topic 2. For example, the understanding of patterns in the motion of stars, planets, and their satellites led humankind to develop the theory of gravitation, allowing us to launch our own satellites and send rockets to the Moon and to Mars; similarly, understanding patterns in genomes has helped in diagnosing and curing diseasesamong thousands of other such examples.. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp101.pdf Topic 3. The branch of Mathematics that studies patterns in whole numbers is called number theory. Number sequences are the most basic and among the most fascinating types of patterns that mathematicians study. Table 1 shows some key number sequences that are studied in Mathematics.. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp101.pdf Topic 4. 1, 1, 1, 1, 1, 1, 1, ... (All 1s) 1, 2, 3, 4, 5, 6, 7, ... (Counting numbers) 1, 3, 5, 7, 9, 11, 13, .... Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp101.pdf Topic 5. Many number sequences can be visualised using pictures. Visualising mathematical objects through pictures or diagrams can be a very fruitful way to understand mathematical patterns and concepts. Let us represent the first seven sequences in Table 1 using the following pictures.. Common misconception: Students may rush the concept and miss why each step follows.
from manim import *
import textwrap
config.background_color = BLACK

class MainScene(Scene):
    def wrap_text(self, text, width=50):
        return '\n'.join(textwrap.wrap(text, width=width))

    def construct(self):
        # --- Subtopic 1: fegp101.pdf Topic 1 ---
        title_0 = Text("fegp101.pdf Topic 1", color=WHITE, weight=BOLD, font_size=44)
        title_0.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_0))

        body_text_0 = self.wrap_text("Mathematics is, in large part, the search for patterns, and for the explanations as to why those patterns exist. Such patterns indeed exist all around usin nature, in our homes and schools, and in the motion of the sun, moon, and stars. They occur in everything that we do and see, from shopping and cooking, to throwing a ball and playing games, to understanding weather patterns and using technology.", width=60)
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
        # --- Subtopic 2: fegp101.pdf Topic 2 ---
        title_1 = Text("fegp101.pdf Topic 2", color=WHITE, weight=BOLD, font_size=44)
        title_1.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_1))

        body_text_1 = self.wrap_text("For example, the understanding of patterns in the motion of stars, planets, and their satellites led humankind to develop the theory of gravitation, allowing us to launch our own satellites and send rockets to the Moon and to Mars; similarly, understanding patterns in genomes has helped in diagnosing and curing diseasesamong thousands of other such examples.", width=60)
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
        # --- Subtopic 3: fegp101.pdf Topic 3 ---
        title_2 = Text("fegp101.pdf Topic 3", color=WHITE, weight=BOLD, font_size=44)
        title_2.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_2))

        body_text_2 = self.wrap_text("The branch of Mathematics that studies patterns in whole numbers is called number theory. Number sequences are the most basic and among the most fascinating types of patterns that mathematicians study. Table 1 shows some key number sequences that are studied in Mathematics.", width=60)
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
        # --- Subtopic 4: fegp101.pdf Topic 4 ---
        title_3 = Text("fegp101.pdf Topic 4", color=WHITE, weight=BOLD, font_size=44)
        title_3.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_3))

        body_text_3 = self.wrap_text("1, 1, 1, 1, 1, 1, 1, ... (All 1s) 1, 2, 3, 4, 5, 6, 7, ... (Counting numbers) 1, 3, 5, 7, 9, 11, 13, ...", width=60)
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
        # --- Subtopic 5: fegp101.pdf Topic 5 ---
        title_4 = Text("fegp101.pdf Topic 5", color=WHITE, weight=BOLD, font_size=44)
        title_4.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_4))

        body_text_4 = self.wrap_text("Many number sequences can be visualised using pictures. Visualising mathematical objects through pictures or diagrams can be a very fruitful way to understand mathematical patterns and concepts. Let us represent the first seven sequences in Table 1 using the following pictures.", width=60)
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