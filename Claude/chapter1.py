"""
Electrostatics - 12th Physics (Tamil Nadu Textbook)
A child-friendly Manim animation covering all major topics from Unit 1.

Topics covered:
  1. Title & Introduction  - What is Electrostatics?
  2. Historical background  - Greeks & Amber
  3. Types of Charges       - Like repel, unlike attract
  4. Coulomb's Law          - Force between charges
  5. Electric Field         - The invisible force field
  6. Electric Dipole        - + and - together
  7. Gauss's Law            - Flux through a surface
  8. Conductors & Dielectrics
  9. Capacitor              - Storing charge
  10. Van de Graaff Generator

Run with:
    manim -pql electrostatics_animation.py ElectrostaticsStory
    # for high quality:
    manim -pqh electrostatics_animation.py ElectrostaticsStory
"""

from manim import *
import numpy as np


# ─────────────────────────── helpers ────────────────────────────────────────

def charge_mob(sign: str, radius: float = 0.35, label_scale: float = 0.9):
    """Return a coloured circle with ± label."""
    if sign == "+":
        c = Circle(radius=radius, fill_color=RED, fill_opacity=1,
                   stroke_color=WHITE, stroke_width=2)
        t = Text("+", color=WHITE).scale(label_scale)
    else:
        c = Circle(radius=radius, fill_color=BLUE, fill_opacity=1,
                   stroke_color=WHITE, stroke_width=2)
        t = Text("−", color=WHITE).scale(label_scale)
    t.move_to(c.get_center())
    return VGroup(c, t)


def arrow_field(start, end, col=YELLOW_B):
    return Arrow(start, end, buff=0.1, color=col,
                 tip_length=0.2, stroke_width=3)


# ─────────────────────────── main scene ─────────────────────────────────────

class ElectrostaticsStory(Scene):
    """Full animated lesson — Electrostatics for children."""

    # ── scene timing helpers ─────────────────────────────────────────────────
    def section_title(self, text: str, color=YELLOW):
        banner = Text(text, color=color, font_size=46, weight=BOLD)
        banner.to_edge(UP)
        self.play(Write(banner), run_time=1.2)
        self.wait(0.6)
        return banner

    def speak(self, *lines, font_size=32, color=WHITE, wait_time=2.5):
        """Show a paragraph of text centred on screen, then fade it."""
        blob = VGroup(*[
            Text(line, font_size=font_size, color=color)
            for line in lines
        ]).arrange(DOWN, buff=0.22)
        blob.center()
        self.play(FadeIn(blob), run_time=0.8)
        self.wait(wait_time)
        self.play(FadeOut(blob), run_time=0.6)

    def clear(self, *extra):
        self.play(*[FadeOut(m) for m in self.mobjects + list(extra)],
                  run_time=0.5)

    # ── 1. TITLE ─────────────────────────────────────────────────────────────
    def scene_title(self):
        title = Text("⚡ ELECTROSTATICS ⚡", font_size=62,
                     gradient=(YELLOW, ORANGE, RED), weight=BOLD)
        sub = Text("12th Physics  •  Unit 1", font_size=30, color=GREY_A)
        sub.next_to(title, DOWN, buff=0.4)
        tagline = Text('"Electricity is just organised lightning!"',
                       font_size=24, color=GOLD_A, slant=ITALIC)
        tagline.next_to(sub, DOWN, buff=0.35)

        # Animated lightning bolts
        bolts = VGroup(*[
            SVGMobject.__class__  # placeholder – we draw manually
        ])
        bolt1 = Line(LEFT * 5 + UP * 2.5, LEFT * 4.2 + UP * 1.2,
                     color=YELLOW, stroke_width=6)
        bolt2 = Line(RIGHT * 5 + UP * 2.5, RIGHT * 4.2 + UP * 1.2,
                     color=YELLOW, stroke_width=6)

        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(sub), FadeIn(tagline), run_time=0.8)
        self.play(ShowPassingFlash(bolt1.copy().set_color(WHITE),
                                   time_width=0.4),
                  ShowPassingFlash(bolt2.copy().set_color(WHITE),
                                   time_width=0.4))
        self.wait(2)
        self.clear()

    # ── 2. INTRODUCTION ──────────────────────────────────────────────────────
    def scene_intro(self):
        hdr = self.section_title("🌍  What is Electrostatics?")

        # Everyday-force icons (simple shapes acting as icons)
        items = [
            ("Normal Force",   "↑", TEAL),
            ("Friction",       "←", ORANGE),
            ("Tension",        "↗", GREEN),
            ("Electromagnetic","⚡", YELLOW),
        ]
        boxes = VGroup()
        for label, icon, col in items:
            box = RoundedRectangle(height=1.3, width=2.2, corner_radius=0.2,
                                   fill_color=col, fill_opacity=0.3,
                                   stroke_color=col)
            txt = Text(icon + "\n" + label, font_size=22, color=WHITE,
                       line_spacing=0.7)
            txt.move_to(box)
            boxes.add(VGroup(box, txt))

        boxes.arrange(RIGHT, buff=0.45)
        boxes.next_to(hdr, DOWN, buff=0.6)

        for b in boxes:
            self.play(FadeIn(b, shift=UP * 0.3), run_time=0.4)

        caption = Text(
            "Except gravity, ALL everyday forces are\n"
            "electromagnetic at the atomic level!",
            font_size=29, color=YELLOW_A, line_spacing=0.8
        ).next_to(boxes, DOWN, buff=0.55)
        self.play(Write(caption))
        self.wait(2.5)

        highlight = SurroundingRectangle(boxes[-1], color=YELLOW, buff=0.1)
        self.play(Create(highlight))
        self.wait(1.5)

        focus = Text("Electrostatics = study of CHARGES AT REST",
                     font_size=33, color=GREEN_A, weight=BOLD)
        focus.to_edge(DOWN)
        self.play(Write(focus))
        self.wait(2)
        self.clear()

    # ── 3. HISTORY ───────────────────────────────────────────────────────────
    def scene_history(self):
        hdr = self.section_title("🏛️  A Story from Ancient Greece", color=GOLD)

        # Timeline bar
        timeline = Line(LEFT * 5, RIGHT * 5, color=GREY_B, stroke_width=3)
        timeline.shift(DOWN * 0.5)

        events = [
            (-4.2, "600 BC\nGreeks & Amber", GOLD_A),
            (-1.0, "18th C\nBenjamin Franklin\n(+) and (−)", ORANGE),
            ( 1.8, "1786\nCoulomb's Law", TEAL),
            ( 4.0, "1897\nJ.J.Thomson\nElectron", GREEN),
        ]
        dots = VGroup()
        labels = VGroup()
        for x, txt, col in events:
            dot = Dot(point=timeline.get_left() + RIGHT * (x + 5),
                      radius=0.12, color=col)
            label = Text(txt, font_size=20, color=col, line_spacing=0.7)
            label.next_to(dot, UP if events.index((x, txt, col)) % 2 == 0
                          else DOWN, buff=0.25)
            dots.add(dot)
            labels.add(label)

        self.play(Create(timeline))
        for d, lbl in zip(dots, labels):
            self.play(FadeIn(d), FadeIn(lbl), run_time=0.5)
        self.wait(2)

        # Amber scene
        amber = RoundedRectangle(height=0.8, width=1.2, corner_radius=0.2,
                                  fill_color=GOLD_E, fill_opacity=0.9,
                                  stroke_color=GOLD)
        amber_lbl = Text("Amber", font_size=20, color=BLACK).move_to(amber)
        amber_grp = VGroup(amber, amber_lbl).shift(LEFT * 3 + DOWN * 2.2)

        leaf = Polygon(ORIGIN, UP * 0.25, RIGHT * 0.4, fill_color=GREEN_D,
                       fill_opacity=1, stroke_color=GREEN)
        leaves = VGroup(*[leaf.copy().shift(
            np.array([np.random.uniform(-1, 1), np.random.uniform(-0.3, 0.3), 0])
            + LEFT * 0.5 + DOWN * 2.5) for _ in range(5)])

        caption2 = Text(
            "Rubbing amber with fur makes it attract\n"
            "small pieces of leaves — it becomes CHARGED!",
            font_size=26, color=WHITE, line_spacing=0.8
        ).to_edge(DOWN)

        self.play(FadeIn(amber_grp), FadeIn(leaves))
        self.play(Write(caption2))
        # Animate leaves flying toward amber
        for lf in leaves:
            self.play(lf.animate.move_to(amber_grp.get_center() +
                                          np.random.uniform(-0.3, 0.3) * RIGHT),
                      run_time=0.4)
        self.wait(2)
        self.clear()

    # ── 4. TYPES OF CHARGES ──────────────────────────────────────────────────
    def scene_charges(self):
        hdr = self.section_title("⚡  Two Kinds of Charges", color=YELLOW)

        # Unlike attract
        pos1 = charge_mob("+").shift(LEFT * 3)
        neg1 = charge_mob("−").shift(RIGHT * 3)
        arrow_attract_L = Arrow(LEFT * 3 + RIGHT * 0.4, LEFT * 1.5,
                                 color=GREEN, buff=0)
        arrow_attract_R = Arrow(RIGHT * 3 + LEFT * 0.4, RIGHT * 1.5,
                                 color=GREEN, buff=0)
        unlike_lbl = Text("Unlike charges  ATTRACT ❤️", font_size=30,
                           color=GREEN_A).to_edge(DOWN)

        self.play(FadeIn(pos1), FadeIn(neg1))
        self.play(GrowArrow(arrow_attract_L), GrowArrow(arrow_attract_R))
        self.play(Write(unlike_lbl))
        self.wait(1.8)

        # Animate them coming close
        self.play(pos1.animate.shift(RIGHT * 1.2),
                  neg1.animate.shift(LEFT * 1.2), run_time=0.8)
        self.wait(1)
        self.play(FadeOut(pos1), FadeOut(neg1),
                  FadeOut(arrow_attract_L), FadeOut(arrow_attract_R),
                  FadeOut(unlike_lbl))

        # Like repel
        pos2 = charge_mob("+").shift(LEFT * 1.5)
        pos3 = charge_mob("+").shift(RIGHT * 1.5)
        arrow_rep_L = Arrow(LEFT * 1.5 + LEFT * 0.4, LEFT * 3.5,
                             color=RED, buff=0)
        arrow_rep_R = Arrow(RIGHT * 1.5 + RIGHT * 0.4, RIGHT * 3.5,
                             color=RED, buff=0)
        like_lbl = Text("Like charges  REPEL 💥", font_size=30,
                         color=RED_A).to_edge(DOWN)

        self.play(FadeIn(pos2), FadeIn(pos3))
        self.play(GrowArrow(arrow_rep_L), GrowArrow(arrow_rep_R))
        self.play(Write(like_lbl))
        self.wait(1.8)
        self.play(pos2.animate.shift(LEFT * 1.2),
                  pos3.animate.shift(RIGHT * 1.2), run_time=0.8)
        self.wait(1)

        # Summary box
        summary = VGroup(
            Text("• Two types: Positive (+) and Negative (−)", font_size=26),
            Text("• Like charges repel each other",            font_size=26, color=RED_A),
            Text("• Unlike charges attract each other",        font_size=26, color=GREEN_A),
            Text("• Net charge = 0  →  Electrically Neutral",  font_size=26, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        box = SurroundingRectangle(summary, color=YELLOW, buff=0.25)
        grp = VGroup(summary, box).center().shift(DOWN * 0.3)

        self.clear()
        hdr2 = self.section_title("⚡  Two Kinds of Charges", color=YELLOW)
        self.play(Create(box), FadeIn(summary))
        self.wait(3)
        self.clear()

    # ── 5. COULOMB'S LAW ─────────────────────────────────────────────────────
    def scene_coulomb(self):
        hdr = self.section_title("📐  Coulomb's Law  (1786)", color=TEAL)

        # Portrait placeholder
        portrait = RoundedRectangle(height=2, width=1.5, corner_radius=0.15,
                                     fill_color=GREY_D, fill_opacity=0.6)
        p_lbl = Text("Coulomb", font_size=20).next_to(portrait, DOWN, buff=0.1)
        portrait_grp = VGroup(portrait, p_lbl).shift(LEFT * 5 + DOWN * 0.5)
        hat = Triangle(fill_color=DARK_BROWN, fill_opacity=0.9,
                        stroke_color=DARK_BROWN).scale(0.35)
        hat.next_to(portrait, UP, buff=-0.25)
        portrait_grp.add(hat)
        self.play(FadeIn(portrait_grp))

        # Formula
        formula = MathTex(
            r"F = k \frac{q_1 \, q_2}{r^2}",
            font_size=68, color=YELLOW
        ).shift(RIGHT * 1.5 + UP * 0.5)

        self.play(Write(formula))

        # Label each part
        labels = VGroup(
            Text("F  = electrostatic force",    font_size=24, color=WHITE),
            Text("k  = 9 × 10⁹ N m²/C²",       font_size=24, color=ORANGE),
            Text("q₁, q₂ = charges",            font_size=24, color=RED_A),
            Text("r  = distance between them",  font_size=24, color=TEAL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        labels.next_to(formula, DOWN, buff=0.45).shift(RIGHT * 0.5)
        self.play(FadeIn(labels), run_time=1.2)
        self.wait(2)

        # Inverse-square demo
        self.play(FadeOut(portrait_grp), FadeOut(labels))
        self.play(formula.animate.to_edge(UP).shift(DOWN * 0.3))

        pos = charge_mob("+").shift(LEFT * 3)
        neg = charge_mob("−")
        dist_line = DoubleArrow(pos.get_right(), neg.get_left(),
                                color=TEAL, buff=0.05, tip_length=0.18)
        dist_lbl = Text("r", font_size=28, color=TEAL)
        dist_lbl.next_to(dist_line, DOWN, buff=0.15)
        force_arr = Arrow(neg.get_right(), neg.get_right() + RIGHT * 1.5,
                          color=GREEN, tip_length=0.22)
        force_lbl = Text("F", font_size=26, color=GREEN)
        force_lbl.next_to(force_arr, UP, buff=0.1)

        self.play(FadeIn(pos), FadeIn(neg), Create(dist_line),
                  FadeIn(dist_lbl))
        self.play(GrowArrow(force_arr), FadeIn(force_lbl))
        self.wait(1.5)

        inv_sq = Text("Double r  →  Force becomes ¼ as strong!",
                      font_size=28, color=YELLOW).to_edge(DOWN)
        self.play(Write(inv_sq))
        # Move neg farther
        self.play(neg.animate.shift(RIGHT * 2),
                  dist_line.animate.stretch_to_fit_width(
                      dist_line.get_width() + 2).shift(RIGHT),
                  force_arr.animate.scale(0.5, about_edge=LEFT),
                  run_time=1.5)
        self.wait(2)
        self.clear()

    # ── 6. ELECTRIC FIELD ────────────────────────────────────────────────────
    def scene_electric_field(self):
        hdr = self.section_title("🌐  Electric Field", color=ORANGE)

        center_charge = charge_mob("+", radius=0.45).move_to(ORIGIN)
        self.play(FadeIn(center_charge))

        # Radial field arrows
        field_arrows = VGroup()
        for angle in np.linspace(0, 2 * np.pi, 12, endpoint=False):
            start = 0.55 * np.array([np.cos(angle), np.sin(angle), 0])
            end   = 1.5  * np.array([np.cos(angle), np.sin(angle), 0])
            a = Arrow(start, end, buff=0, color=ORANGE,
                      tip_length=0.18, stroke_width=2.5)
            field_arrows.add(a)

        self.play(LaggedStartMap(GrowArrow, field_arrows,
                                  lag_ratio=0.08), run_time=1.5)

        formula = MathTex(r"\vec{E} = \frac{F}{q_0} = k\frac{q}{r^2}\hat{r}",
                          font_size=44, color=YELLOW)
        formula.to_edge(DOWN).shift(UP * 0.2)
        self.play(Write(formula))
        self.wait(1.5)

        caption = Text("Every charge creates an invisible 'field'\n"
                       "that pushes or pulls other charges!",
                       font_size=27, color=WHITE, line_spacing=0.8)
        caption.next_to(formula, UP, buff=0.3)
        self.play(FadeIn(caption))
        self.wait(2)

        # Field lines for negative charge
        self.play(FadeOut(caption), FadeOut(formula))
        neg_c = charge_mob("−", radius=0.45).move_to(ORIGIN)
        in_arrows = VGroup()
        for angle in np.linspace(0, 2 * np.pi, 12, endpoint=False):
            start = 1.5 * np.array([np.cos(angle), np.sin(angle), 0])
            end   = 0.55 * np.array([np.cos(angle), np.sin(angle), 0])
            a = Arrow(start, end, buff=0, color=BLUE_B,
                      tip_length=0.18, stroke_width=2.5)
            in_arrows.add(a)

        note = VGroup(
            Text("Positive charge → field points OUTWARD",
                 font_size=25, color=ORANGE),
            Text("Negative charge → field points INWARD",
                 font_size=25, color=BLUE_B),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN)

        self.play(Transform(center_charge, neg_c),
                  Transform(field_arrows, in_arrows), run_time=1.2)
        self.play(FadeIn(note))
        self.wait(2.5)
        self.clear()

    # ── 7. ELECTRIC DIPOLE ───────────────────────────────────────────────────
    def scene_dipole(self):
        hdr = self.section_title("🔗  Electric Dipole", color=PURPLE)

        pos_c = charge_mob("+").shift(LEFT * 1.5)
        neg_c = charge_mob("−").shift(RIGHT * 1.5)
        d_line = DoubleArrow(pos_c.get_right(), neg_c.get_left(),
                              color=WHITE, tip_length=0.16, buff=0.05)
        d_lbl = Text("2a", font_size=26, color=WHITE).next_to(d_line, DOWN, 0.15)
        dipole_arrow = Arrow(LEFT * 1.5, RIGHT * 1.5,
                              color=PURPLE, tip_length=0.25, buff=0)
        dipole_arrow.shift(UP * 0.8)
        p_lbl = MathTex(r"\vec{p} = q \cdot 2a", font_size=36, color=PURPLE)
        p_lbl.next_to(dipole_arrow, UP, buff=0.15)

        self.play(FadeIn(pos_c), FadeIn(neg_c), Create(d_line), FadeIn(d_lbl))
        self.play(GrowArrow(dipole_arrow), Write(p_lbl))

        example = Text(
            "Example: Water molecule (H₂O) is a natural dipole!\n"
            "This is why water is such a great solvent.",
            font_size=26, color=TEAL_A, line_spacing=0.8
        ).to_edge(DOWN)
        self.play(Write(example))
        self.wait(2.5)
        self.clear()

    # ── 8. GAUSS'S LAW ───────────────────────────────────────────────────────
    def scene_gauss(self):
        hdr = self.section_title("🔵  Gauss's Law", color=BLUE)

        # Closed surface (circle) around charges
        gaussian = Circle(radius=2, color=TEAL_C, stroke_width=3)
        enclosed = charge_mob("+", radius=0.35)
        self.play(Create(gaussian), FadeIn(enclosed))

        # Flux arrows piercing the surface
        flux_arrows = VGroup()
        for angle in np.linspace(0, 2 * np.pi, 8, endpoint=False):
            pt = 2 * np.array([np.cos(angle), np.sin(angle), 0])
            a  = Arrow(pt * 0.55, pt * 1.1, buff=0,
                       color=YELLOW, tip_length=0.18, stroke_width=2.5)
            flux_arrows.add(a)
        self.play(LaggedStartMap(GrowArrow, flux_arrows, lag_ratio=0.1))

        formula = MathTex(
            r"\oint \vec{E} \cdot d\vec{A} = \frac{Q_{enc}}{\varepsilon_0}",
            font_size=50, color=YELLOW
        ).to_edge(DOWN).shift(UP * 0.3)
        self.play(Write(formula))

        child_text = Text(
            "Think of a balloon around a charge:\n"
            "All field lines that go in MUST come out.\n"
            "The total 'flow' = charge inside ÷ ε₀",
            font_size=25, color=WHITE, line_spacing=0.8
        ).next_to(formula, UP, buff=0.3)
        self.play(FadeIn(child_text))
        self.wait(3)
        self.clear()

    # ── 9. CONDUCTORS & DIELECTRICS ─────────────────────────────────────────
    def scene_conductors(self):
        hdr = self.section_title("🪛  Conductors vs Dielectrics", color=GOLD)

        # Conductor
        cond = RoundedRectangle(height=2.2, width=2.8, corner_radius=0.25,
                                 fill_color=GREY_D, fill_opacity=0.7,
                                 stroke_color=GOLD).shift(LEFT * 3)
        cond_lbl = Text("CONDUCTOR\n(e.g. Copper)",
                         font_size=22, color=GOLD_A, line_spacing=0.75)
        cond_lbl.move_to(cond)

        # Charges on surface
        surf_charges = VGroup(*[
            charge_mob("+", radius=0.18).move_to(
                cond.get_boundary_point(np.array([np.cos(a), np.sin(a), 0]))
            ) for a in np.linspace(0, 2 * np.pi, 8, endpoint=False)
        ])

        # Dielectric
        diel = RoundedRectangle(height=2.2, width=2.8, corner_radius=0.25,
                                 fill_color=DARK_BLUE, fill_opacity=0.6,
                                 stroke_color=BLUE_C).shift(RIGHT * 3)
        diel_lbl = Text("DIELECTRIC\n(e.g. Glass, Paper)",
                         font_size=22, color=BLUE_C, line_spacing=0.75)
        diel_lbl.move_to(diel)

        # Polarised dipoles inside
        dip_arrows = VGroup(*[
            Arrow(diel.get_left() + RIGHT * 0.5 + DOWN * 0.5 * i +
                  RIGHT * 0.9 * j,
                  diel.get_left() + RIGHT * 1.1 + DOWN * 0.5 * i +
                  RIGHT * 0.9 * j,
                  buff=0, color=TEAL, tip_length=0.15, stroke_width=2)
            for i in range(4) for j in range(2)
        ])

        self.play(FadeIn(cond), FadeIn(cond_lbl), FadeIn(diel), FadeIn(diel_lbl))
        self.play(LaggedStartMap(FadeIn, surf_charges, lag_ratio=0.1))
        self.play(LaggedStartMap(GrowArrow, dip_arrows, lag_ratio=0.05))

        bullets = VGroup(
            Text("Conductor: charges move FREELY on surface",
                 font_size=24, color=GOLD_A),
            Text("Inside conductor: E = 0 (field is zero!)",
                 font_size=24, color=GOLD_A),
            Text("Dielectric: charges shift slightly → Polarisation",
                 font_size=24, color=BLUE_C),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(DOWN)
        self.play(FadeIn(bullets))
        self.wait(3)
        self.clear()

    # ── 10. CAPACITOR ────────────────────────────────────────────────────────
    def scene_capacitor(self):
        hdr = self.section_title("🔋  Capacitor — Storing Charge", color=GREEN)

        # Two parallel plates
        plate1 = Rectangle(height=2.5, width=0.25, fill_color=GREY_C,
                            fill_opacity=1, stroke_color=WHITE).shift(LEFT * 1.5)
        plate2 = Rectangle(height=2.5, width=0.25, fill_color=GREY_C,
                            fill_opacity=1, stroke_color=WHITE).shift(RIGHT * 1.5)

        # +/- charges on plates
        for y in np.linspace(-1, 1, 5):
            charge_mob("+", radius=0.16).shift(LEFT * 1.28 + UP * y).set_z_index(2)
        pos_signs = VGroup(*[
            Text("+", color=RED, font_size=22).shift(LEFT * 1.22 + UP * y)
            for y in np.linspace(-1, 1, 5)
        ])
        neg_signs = VGroup(*[
            Text("−", color=BLUE, font_size=22).shift(RIGHT * 1.22 + UP * y)
            for y in np.linspace(-1, 1, 5)
        ])

        # Uniform E-field arrows between plates
        e_arrows = VGroup(*[
            Arrow(LEFT * 1.1 + UP * y, RIGHT * 1.1 + UP * y,
                  buff=0, color=YELLOW, tip_length=0.18, stroke_width=2.5)
            for y in np.linspace(-0.8, 0.8, 4)
        ])

        formula = MathTex(r"C = \frac{Q}{V} = \frac{\varepsilon_0 A}{d}",
                           font_size=46, color=GREEN_A).to_edge(DOWN).shift(UP * 0.3)

        self.play(FadeIn(plate1), FadeIn(plate2))
        self.play(FadeIn(pos_signs), FadeIn(neg_signs))
        self.play(LaggedStartMap(GrowArrow, e_arrows, lag_ratio=0.1))
        self.play(Write(formula))

        note = Text("A capacitor stores electrical energy\n"
                    "by separating + and − charges on two plates!",
                    font_size=26, color=WHITE, line_spacing=0.8)
        note.next_to(formula, UP, buff=0.25)
        self.play(FadeIn(note))
        self.wait(2.5)
        self.clear()

    # ── 11. VAN DE GRAAFF GENERATOR ──────────────────────────────────────────
    def scene_van_de_graaff(self):
        hdr = self.section_title("🌩️  Van de Graaff Generator", color=YELLOW)

        # Dome (large metal sphere)
        dome = Circle(radius=1.5, fill_color=GREY_C, fill_opacity=0.5,
                       stroke_color=GOLD, stroke_width=4).shift(UP * 1.3)
        dome_lbl = Text("Metal Dome", font_size=22, color=GOLD_A)
        dome_lbl.next_to(dome, UP, buff=0.1)

        # Column
        col = Rectangle(height=2.5, width=0.5, fill_color=GREY_E,
                         fill_opacity=0.8, stroke_color=WHITE)
        col.next_to(dome, DOWN, buff=0)

        # Belt (moving line)
        belt_path = Line(col.get_bottom(), dome.get_bottom(),
                          color=ORANGE, stroke_width=8)

        self.play(Create(dome), FadeIn(dome_lbl), FadeIn(col))
        self.play(Create(belt_path))

        # Charges building up on dome
        dome_charges = VGroup(*[
            Text("+", color=RED, font_size=26).move_to(
                dome.point_from_proportion(t))
            for t in np.linspace(0.0, 0.95, 10)
        ])
        self.play(LaggedStartMap(FadeIn, dome_charges, lag_ratio=0.1))

        # Lightning bolt to ground
        bolt = Line(dome.get_right() + RIGHT * 0.1,
                    dome.get_right() + RIGHT * 2 + DOWN * 1.5,
                    color=YELLOW, stroke_width=6)
        self.play(ShowPassingFlash(bolt, time_width=0.5, run_time=1.2))
        self.play(ShowPassingFlash(bolt.copy().set_color(WHITE),
                                   time_width=0.4, run_time=0.8))

        caption = Text(
            "Van de Graaff generator builds up HUGE charges\n"
            "on a metal dome — creating sparks like lightning!",
            font_size=26, color=WHITE, line_spacing=0.8
        ).to_edge(DOWN)
        self.play(Write(caption))
        self.wait(3)
        self.clear()

    # ── 12. SUMMARY ──────────────────────────────────────────────────────────
    def scene_summary(self):
        title = Text("📚  Unit 1 — Summary", font_size=50,
                      color=YELLOW, weight=BOLD).to_edge(UP)
        self.play(Write(title))

        points = [
            ("⚡", "Electrostatics — charges at REST",             WHITE),
            ("±", "Two types of charge: + and −",                  RED_A),
            ("📐", "Coulomb's Law: F = k q₁q₂ / r²",              TEAL),
            ("🌐", "Electric Field E points away from +",          ORANGE),
            ("🔗", "Dipole = + and − separated by distance 2a",    PURPLE),
            ("🔵", "Gauss's Law: total flux = Q_enc / ε₀",         BLUE_C),
            ("🪛", "Conductor: E=0 inside; Dielectric: polarises", GOLD_A),
            ("🔋", "Capacitor stores charge: C = Q/V",             GREEN_A),
            ("🌩️", "Van de Graaff: high voltage machine",          YELLOW),
        ]

        items = VGroup(*[
            Text(f"{icon}  {txt}", font_size=24, color=col)
            for icon, txt, col in points
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        items.next_to(title, DOWN, buff=0.4)
        items.shift(LEFT * 0.5)

        for item in items:
            self.play(FadeIn(item, shift=RIGHT * 0.3), run_time=0.3)
        self.wait(3)

        farewell = Text("Great job! You've mastered Electrostatics! 🎉",
                         font_size=34, color=GREEN_A, weight=BOLD)
        farewell.to_edge(DOWN)
        self.play(Write(farewell))
        self.wait(3)
        self.play(*[FadeOut(m) for m in self.mobjects])

    # ── MAIN ─────────────────────────────────────────────────────────────────
    def construct(self):
        self.scene_title()
        self.scene_intro()
        self.scene_history()
        self.scene_charges()
        self.scene_coulomb()
        self.scene_electric_field()
        self.scene_dipole()
        self.scene_gauss()
        self.scene_conductors()
        self.scene_capacitor()
        self.scene_van_de_graaff()
        self.scene_summary()