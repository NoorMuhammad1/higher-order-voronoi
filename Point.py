import numpy as np

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def distance_to(self, other):
        """Compute Euclidean distance between two points."""
        return np.sqrt((self.x - other.x)**2 + (self.y - other.y)**2)