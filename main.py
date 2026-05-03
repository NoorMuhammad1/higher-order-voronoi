import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import distance_matrix,Voronoi, voronoi_plot_2d

def create_basic_voronoi(points):
    vor = Voronoi(points)
    fig = voronoi_plot_2d(vor)
    plt.show()
    return vor

def find_k_nearest_neighbors(points, k):
    dist_matrix = distance_matrix(points, points)
    # For each point, find the indices of the k nearest neighbors (excluding itself)
    nearest_neighbor_indices = np.argsort(dist_matrix, axis=1)[:, 1:k+1]
    return nearest_neighbor_indices

# Example usage
if __name__ == "__main__":
    points = np.array([[0, 0], [1, 0], [0, 1], [1, 1], [0.5, 0.5]])
    create_basic_voronoi(points)
    k = 2
    nearest_neighbors = find_k_nearest_neighbors(points, k)
    print("Nearest Neighbors Indices:\n", nearest_neighbors)
