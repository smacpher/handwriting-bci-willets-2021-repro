from manim import *
import numpy as np

class TimeWarpInSteps(Scene):
    def construct(self):
        # White background
        self.camera.background_color = WHITE

        # Axes
        axes = Axes(
            x_range=[0, 10, 1],
            y_range=[-0.5, 2.5, 1],
            x_length=10,
            y_length=4,
            axis_config={"include_tip": False, "color": BLACK},
        )
        x_label = Text("Time steps", font="Helvetica", font_size=20, color=BLACK).next_to(axes.x_axis, DOWN)
        y_label = Text("Firing rate", font="Helvetica", font_size=20, color=BLACK).rotate(PI/2).next_to(axes.y_axis, LEFT)
        self.add(axes, x_label, y_label)

        # Vertical dashed line at x = 1 labeled "Start writing"
        x_start = 1
        x_pos = axes.c2p(x_start, 0)[0]
        y_bottom = axes.c2p(x_start, axes.y_range[0])[1]
        y_top = axes.c2p(x_start, axes.y_range[1])[1]

        # Dashed line
        vline = DashedLine(
            start=[x_pos, y_bottom, 0],
            end=[x_pos, y_top, 0],
            color=BLACK,
            dashed_ratio=0.5,
            dash_length=0.05
        ).set_stroke(width=2)

        # Label
        label = Text("Start writing", font="Helvetica", font_size=20, color=BLACK).next_to(vline, UP, buff=0.2)

        # Animate
        self.play(Create(vline), FadeIn(label))

        # True signal (2 Gaussian humps)
        x = np.linspace(0, 10, 400)
        def true_signal(x): 
            return (
                np.exp(-((x - 3)**2) / 0.5) +
                1.5 * np.exp(-((x - 7)**2) / 1.0)
            )
        y_true = true_signal(x)

        true_graph = axes.plot_line_graph(
            x_values=x,
            y_values=y_true,
            line_color=GREEN_D,
            vertex_dot_radius=0,
            add_vertex_dots=False,
        ).set_stroke(width=4)
        true_label = Text("True signal", font="Helvetica", font_size=24, color=GREEN_D).next_to(true_graph, UP).shift(LEFT * 2)

        # Warped signal (initially shifted to the left)
        x_shifted = x - 1.5
        y_shifted = true_signal(x_shifted)
        warped_graph = axes.plot_line_graph(
            x_values=x,
            y_values=y_shifted,
            line_color=RED_D,
            vertex_dot_radius=0,
            add_vertex_dots=False,
        ).set_stroke(width=4)
        warped_label = Text("Shifted signal", font="Helvetica", font_size=24, color=RED_D).next_to(warped_graph, DOWN).shift(RIGHT * 2)

        # Show both signals
        self.play(Create(true_graph), FadeIn(true_label))
        self.play(Create(warped_graph), FadeIn(warped_label))
        self.wait()

        # Step 2: Animate a shift left (visual movement)
        shift_distance = 1.5  # Matches how much x was shifted
        self.play(warped_graph.animate.shift(LEFT * shift_distance), run_time=2)
        self.wait()

