import math

def geometric_median(points, eps=1e-6):
    x = sum(p[0] for p in points) / len(points)
    y = sum(p[1] for p in points) / len(points)
    while True:
        num_x = num_y = den = 0
        for (xi, yi) in points:
            d = math.hypot(x - xi, y - yi)
            if d < eps:
                continue
            w = 1 / d
            num_x += xi * w
            num_y += yi * w
            den += w
        x_new, y_new = num_x / den, num_y / den
        if math.hypot(x - x_new, y - y_new) < eps:
            break
        x, y = x_new, y_new
    return (x, y)

# Example usage
points = [(0, 0), (2, 2), (3, 1), (5, 4)]
print("Best location:", geometric_median(points))
