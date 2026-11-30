from manim import *
import numpy as np

class TimeCompressionFrameByFrame(Scene):
    def construct(self):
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
        y_label = Text("Firing rate", font="Helvetica", font_size=20, color=BLACK).rotate(PI / 2).next_to(axes.y_axis, LEFT)
        self.add(axes, x_label, y_label)

        # Vertical dashed line at x = 1 labeled "Start writing"
        x_start = 1
        x_pos = axes.c2p(x_start, 0)[0]
        y_bottom = axes.c2p(x_start, axes.y_range[0])[1]
        y_top = axes.c2p(x_start, axes.y_range[1])[1]

        vline = DashedLine(
            start=[x_pos, y_bottom, 0],
            end=[x_pos, y_top, 0],
            color=BLACK,
            dashed_ratio=0.5,
            dash_length=0.05
        ).set_stroke(width=2)

        vline_label = Text("Start writing", font="Helvetica", font_size=20, color=BLACK).next_to(vline, UP, buff=0.2)
        self.play(Create(vline), FadeIn(vline_label))

        # True signal
        x = np.linspace(0, 10, 400)

        def true_signal(x):
            return (
                np.exp(-((x - 3) ** 2) / 0.5) +
                1.5 * np.exp(-((x - 7) ** 2) / 1.0)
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

        self.play(Create(true_graph), FadeIn(true_label))
        self.wait()

        # Stretched signal setup
        stretch_factor = 0.6  # more stretched
        x_stretched = stretch_factor * x
        y_stretched = true_signal(x_stretched)

        # Label for the stretched signal
        warped_label = Text("Compressed signal", font="Helvetica", font_size=24, color=RED_D)

        # Animate in static stretched signal
        initial_stretched_graph = axes.plot_line_graph(
            x_values=x,
            y_values=y_stretched,
            line_color=RED_D,
            vertex_dot_radius=0,
            add_vertex_dots=False,
        ).set_stroke(width=4)

        warped_label.next_to(initial_stretched_graph, DOWN).shift(RIGHT * 2)
        self.play(Create(initial_stretched_graph), FadeIn(warped_label))
        self.wait()

        # ValueTracker for compression
        compression = ValueTracker(0.0)

        # Dynamic version for frame-by-frame compression
        def get_compressed_graph():
            x_current = (1 - compression.get_value()) * x_stretched + compression.get_value() * x
            y_current = true_signal(x_current)
            return axes.plot_line_graph(
                x_values=x,
                y_values=y_current,
                line_color=RED_D,
                vertex_dot_radius=0,
                add_vertex_dots=False,
            ).set_stroke(width=4)

        warped_graph = always_redraw(get_compressed_graph)

        # Swap static with animated version
        self.remove(initial_stretched_graph)
        self.add(warped_graph)

        # Animate compression
        self.play(compression.animate.set_value(1.0), run_time=3)
        self.wait()
