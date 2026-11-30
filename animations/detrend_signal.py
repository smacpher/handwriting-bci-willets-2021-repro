from manim import *
import numpy as np

class InPlaceDetrendAndSmooth(Scene):
    def construct(self):
        # Set white background
        self.camera.background_color = WHITE

        # Set up axes
        axes = Axes(
            x_range=[0, 10, 1],
            y_range=[-2, 8, 1],
            x_length=10,
            y_length=5,
            axis_config={"include_tip": False, "color": BLACK},
        )

        # Add axis labels using Manim's built-in method
        labels = axes.get_axis_labels(
            x_label=Text("Time", font="Helvetica", font_size=22),
            y_label=Text("Firing rate", font="Helvetica", font_size=22)
        ).set_color(BLACK)

        self.add(axes, labels)

        # Generate noisy signal with trend
        x = np.linspace(0, 10, 200)
        trend = 0.15 * x
        noise = 0.5 * np.random.randn(len(x))
        y_noisy = (trend + noise) * 3.0 

        # Plot noisy signal
        graph = axes.plot_line_graph(
            x_values=x,
            y_values=y_noisy,
            line_color=BLUE_D,
            vertex_dot_radius=0,
            add_vertex_dots=False,
        ).set_stroke(width=4)

        self.play(Create(graph), run_time=2)
        self.wait()

        # Detrend
        coeffs = np.polyfit(x, y_noisy, 1)
        y_detrended = y_noisy - (coeffs[0] * x + coeffs[1])

        graph_detrended = axes.plot_line_graph(
            x_values=x,
            y_values=y_detrended,
            line_color=ORANGE,
            vertex_dot_radius=0,
            add_vertex_dots=False,
        ).set_stroke(width=4)

        self.play(Transform(graph, graph_detrended), run_time=2)
        self.wait()

        # Smooth
        window = 5
        y_smoothed = np.convolve(y_detrended, np.ones(window) / window, mode="same")

        graph_smoothed = axes.plot_line_graph(
            x_values=x,
            y_values=y_smoothed,
            line_color=GREEN_D,
            vertex_dot_radius=0,
            add_vertex_dots=False,
        ).set_stroke(width=4)

        self.play(Transform(graph, graph_smoothed), run_time=2)
        self.wait()
