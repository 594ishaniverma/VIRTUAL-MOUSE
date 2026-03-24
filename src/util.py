import numpy as np

def get_angle(a, b, c):
    """Calculates the angle between three MediaPipe landmarks."""
    # We use .x and .y instead of [0] and [1]
    radians = np.arctan2(c.y - b.y, c.x - b.x) - np.arctan2(a.y - b.y, a.x - b.x)
    angle = np.abs(radians * 180.0 / np.pi)
    
    # Ensure the angle is always between 0 and 180 degrees
    if angle > 180.0:
        angle = 360.0 - angle
        
    return angle


#calculating the distance between two points using euclidean distance formula
import math

def get_distance(p1, p2):
    """Calculates Euclidean distance between two MediaPipe landmarks."""
    # MediaPipe landmarks use .x and .y attributes
    return math.sqrt((p1.x - p2.x)**2 + (p1.y - p2.y)**2)