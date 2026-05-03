import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import Voronoi, voronoi_plot_2d, KDTree
from matplotlib.backend_bases import MouseButton
from matplotlib.widgets import TextBox

class InteractiveVoronoi:
    def __init__(self, k):
        self.fig, self.ax = plt.subplots()
        self.ax.set_xlim(0, 100)
        self.ax.set_ylim(0, 100)
        self.points = np.array([])
        self.k = k  # The order of the Voronoi diagram
        self.tree = None  # KDTree, initialized when first point is added
        
        # Setup a text box for user input of k
        axbox = plt.axes([0.81, 0.05, 0.1, 0.075])
        self.text_box = TextBox(axbox, 'Enter k', initial=str(self.k))
        self.text_box.on_submit(self.submit_k)

        # Connect the click event to the handler
        self.cid = self.fig.canvas.mpl_connect('button_press_event', self.onclick)

    def submit_k(self, text):
        """ Update the value of k based on user input. """
        try:
            self.k = int(text)
            if self.k < 1:
                self.k = 1  # Ensure k is at least 1
        except ValueError:
            self.k = 1  # Default to 1 if input is invalid
        self.update_voronoi()

    def update_voronoi(self):
        """ Update and redraw the k-order Voronoi diagram or a bisector if only two points. """
        self.ax.clear()  # Clear existing content
        self.ax.plot(self.points[:, 0], self.points[:, 1], 'bo')  # Show points as blue dots

        if len(self.points) == 2:
            # Compute and draw the bisector for exactly two points
            p1, p2 = self.points
            midpoint = (p1 + p2) / 2
            dx, dy = p2[0] - p1[0], p2[1] - p1[1]
            if dx != 0:
                slope = -dy / dx
                intercept = midpoint[1] - slope * midpoint[0]
                x_values = np.array([0, 100])
                y_values = slope * x_values + intercept
                self.ax.plot(x_values, y_values, 'r--')  # Red dashed line for the bisector
            else:
                self.ax.axvline(x=midpoint[0], color='r', linestyle='--')  # Vertical line for vertical bisector
        elif len(self.points) > 2:
            self.tree = KDTree(self.points)
            for point in self.points:
                _, indices = self.tree.query(point, k=min(self.k, len(self.points)))
                neighbors = self.points[indices]
                unique_neighbors = np.unique(neighbors, axis=0)
                print(f"Computing Voronoi for Point: {point}, Neighbors: {unique_neighbors}")
                if len(unique_neighbors) >= self.k and len(set(map(tuple, neighbors))) >= self.k:
                    try:
                        vor = Voronoi(neighbors)
                        voronoi_plot_2d(vor, ax=self.ax, show_vertices=False, line_colors='orange')
                    except Exception as e:
                        print(f"Error computing Voronoi for point {point}: {e}")
                        continue

        self.ax.set_xlim([0, 100])
        self.ax.set_ylim([0, 100])
        plt.draw()



    def onclick(self, event):
        """ Handle the mouse click event for adding points. """
        if event.button == MouseButton.LEFT and event.xdata is not None and event.ydata is not None:
            new_point = [event.xdata, event.ydata]
            if self.points.size == 0:
                self.points = np.array([new_point])
            else:
                self.points = np.vstack([self.points, new_point])
            self.update_voronoi()

    def show(self):
        """ Display the interactive plot. """
        plt.show()

if __name__ == "__main__":
    iv = InteractiveVoronoi(k=1)  # Start with k = 3
    iv.show()
