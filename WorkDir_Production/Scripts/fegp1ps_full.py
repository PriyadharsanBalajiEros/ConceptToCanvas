# NARRATION: Topic: fegp1ps.pdf Topic 1. Published at the Publication Division by the Secretary, National Council of Educational Research and Training, Sri Aurobindo Marg, New Delhi 110016 and printed at B.R. Printers C-46/2, Lawrence Road, Industrial Area, New Delhi-110035. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp1ps.pdf Topic 2. No part of this publication may be reproduced, stored in a retrieval system or transmitted, in any form or by any means, electronic, mechanical, photocopying, recording or otherwise without the prior permission of the publisher. This book is sold subject to the condition that it shall not, by way of trade, be lent, re-sold, hired out or otherwise disposed of without the publishers consent, in any form of binding or cover other than that in which it is published. The correct price of this publication is the price printed on this page, Any revised price indicated by a rubber stamp or by a sticker or by any other means is incorrect and should be unacceptable.. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp1ps.pdf Topic 3. OFFICES OF THE PUBLICATION Division, NCERT NCERT Campus Sri Aurobindo Marg New Delhi 110 016 Phone : 011-26562708 108, 100 Feet Road Hosdakere Halli Extension Banashankari III Stage Bengaluru 560 085 Phone : 080-26725740 Navjivan Trust Building P.O. Navjivan Ahmedabad 380 014 Phone : 079-27541446 CWC Campus Opp. Dhankal Bus Stop Panihati Kolkata 700 114 Phone : 033-25530454 CWC Complex Maligaon Guwahati 781 021 Phone : 0361-2674869. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp1ps.pdf Topic 4. The National Education Policy (NEP) 2020 envisages a system of education in the country that is rooted in Indian ethos and its civilisational accomplishments in all domains of human endeavour and knowledge, while at the same time preparing the students to constructively engage with the prospects and challenges of the twenty-first century. The basis for this aspirational vision has been well laid out by the National Curriculum Framework for School Education (NCFSE) 2023 across curricular areas at all stages. Nurturing the students inherent abilities touching upon all the five planes of human existence, the panchakoshas, in the Foundational and the Preparatory Stages has paved the way for the progression of their learning further at the Middle Stage.. Common misconception: Students may rush the concept and miss why each step follows. Topic: fegp1ps.pdf Topic 5. pedagogues, and practising teachers as their members, have made all possible efforts to develop such textbooks. Ganita Prakash, the textbook of Mathematics for Grade 6, is one of these. The textbook is a captivating journey through the world of mathematics designed for Grade 6 students.. Common misconception: Students may rush the concept and miss why each step follows.
from manim import *
import textwrap
config.background_color = BLACK

class MainScene(Scene):
    def wrap_text(self, text, width=50):
        return '\n'.join(textwrap.wrap(text, width=width))

    def construct(self):
        # --- Subtopic 1: fegp1ps.pdf Topic 1 ---
        title_0 = Text("fegp1ps.pdf Topic 1", color=WHITE, weight=BOLD, font_size=44)
        title_0.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_0))

        body_text_0 = self.wrap_text("Published at the Publication Division by the Secretary, National Council of Educational Research and Training, Sri Aurobindo Marg, New Delhi 110016 and printed at B.R. Printers C-46/2, Lawrence Road, Industrial Area, New Delhi-110035", width=60)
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
        # --- Subtopic 2: fegp1ps.pdf Topic 2 ---
        title_1 = Text("fegp1ps.pdf Topic 2", color=WHITE, weight=BOLD, font_size=44)
        title_1.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_1))

        body_text_1 = self.wrap_text("No part of this publication may be reproduced, stored in a retrieval system or transmitted, in any form or by any means, electronic, mechanical, photocopying, recording or otherwise without the prior permission of the publisher. This book is sold subject to the condition that it shall not, by way of trade, be lent, re-sold, hired out or otherwise disposed of without the publishers consent, in any form of binding or cover other than that in which it is published. The correct price of this publication is the price printed on this page, Any revised price indicated by a rubber stamp or by a sticker or by any other means is incorrect and should be unacceptable.", width=60)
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
        # --- Subtopic 3: fegp1ps.pdf Topic 3 ---
        title_2 = Text("fegp1ps.pdf Topic 3", color=WHITE, weight=BOLD, font_size=44)
        title_2.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_2))

        body_text_2 = self.wrap_text("OFFICES OF THE PUBLICATION Division, NCERT NCERT Campus Sri Aurobindo Marg New Delhi 110 016 Phone : 011-26562708 108, 100 Feet Road Hosdakere Halli Extension Banashankari III Stage Bengaluru 560 085 Phone : 080-26725740 Navjivan Trust Building P.O. Navjivan Ahmedabad 380 014 Phone : 079-27541446 CWC Campus Opp. Dhankal Bus Stop Panihati Kolkata 700 114 Phone : 033-25530454 CWC Complex Maligaon Guwahati 781 021 Phone : 0361-2674869", width=60)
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
        # --- Subtopic 4: fegp1ps.pdf Topic 4 ---
        title_3 = Text("fegp1ps.pdf Topic 4", color=WHITE, weight=BOLD, font_size=44)
        title_3.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_3))

        body_text_3 = self.wrap_text("The National Education Policy (NEP) 2020 envisages a system of education in the country that is rooted in Indian ethos and its civilisational accomplishments in all domains of human endeavour and knowledge, while at the same time preparing the students to constructively engage with the prospects and challenges of the twenty-first century. The basis for this aspirational vision has been well laid out by the National Curriculum Framework for School Education (NCFSE) 2023 across curricular areas at all stages. Nurturing the students inherent abilities touching upon all the five planes of human existence, the panchakoshas, in the Foundational and the Preparatory Stages has paved the way for the progression of their learning further at the Middle Stage.", width=60)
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
        # --- Subtopic 5: fegp1ps.pdf Topic 5 ---
        title_4 = Text("fegp1ps.pdf Topic 5", color=WHITE, weight=BOLD, font_size=44)
        title_4.to_edge(UP, buff=0.7)
        self.play(FadeIn(title_4))

        body_text_4 = self.wrap_text("pedagogues, and practising teachers as their members, have made all possible efforts to develop such textbooks. Ganita Prakash, the textbook of Mathematics for Grade 6, is one of these. The textbook is a captivating journey through the world of mathematics designed for Grade 6 students.", width=60)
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