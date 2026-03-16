from math import sqrt

def radius_sum(r1, r2):
    return r1 + r2

def euclid_distance(x1, y1, x2, y2):
    return sqrt((x2 - x1)**2 + (y2 - y1)**2)

def has_intersection(circle_1, circle_2):

    d = euclid_distance(
        circle_1["x"], circle_1["y"],
        circle_2["x"], circle_2["y"]
    )

    r_sum = radius_sum(circle_1["r"], circle_2["r"])
    r_diff = abs(circle_1["r"] - circle_2["r"])

    if d > r_sum:
        return {"is_intersection": False, "intersection_count": 0}

    elif d == r_sum:
        return {"is_intersection": True, "intersection_count": 1}

    elif d < r_diff:
        return {"is_intersection": False, "intersection_count": 0}

    elif d == r_diff:
        return {"is_intersection": True, "intersection_count": 1}

    else:
        return {"is_intersection": True, "intersection_count": 2}