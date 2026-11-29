import math
import matplotlib.pyplot as plt  # pip install matplotlib

shapes = {
    "1": [[0, 0], [4, 0], [2, 3]],           # triangle
    "2": [[0, 0], [3, 0], [3, 3], [0, 3]],   # square
    "3": [[0, 0], [5, 0], [5, 2], [0, 2]],   # rectangle
}


def multiply(a, b):
    # row times column, add it up
    result = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    for i in range(3):
        for j in range(3):
            for k in range(3):
                result[i][j] += a[i][k] * b[k][j]
    return result


def apply_matrix(m, p):
    x = m[0][0] * p[0] + m[0][1] * p[1] + m[0][2]
    y = m[1][0] * p[0] + m[1][1] * p[1] + m[1][2]
    return [x, y]


def area(pts):
    # shoelace formula
    total = 0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % len(pts)]  # % wraps back to the first point
        total += x1 * y2 - x2 * y1
    return abs(total) / 2


def make_matrix(choice):
    if choice == "1":
        sx = float(input("  x scale: "))
        sy = float(input("  y scale: "))
        return [[sx, 0, 0], [0, sy, 0], [0, 0, 1]]
    if choice == "2":
        r = math.radians(float(input("  degrees: ")))  # python uses radians
        return [[math.cos(r), -math.sin(r), 0], [math.sin(r), math.cos(r), 0], [0, 0, 1]]
    if choice == "3":
        axis = input("  reflect over x or y: ")
        if axis == "x":
            return [[1, 0, 0], [0, -1, 0], [0, 0, 1]]
        return [[-1, 0, 0], [0, 1, 0], [0, 0, 1]]
    if choice == "4":
        sh = float(input("  shear amount (x direction): "))
        return [[1, sh, 0], [0, 1, 0], [0, 0, 1]]
    if choice == "5":
        dx = float(input("  move x: "))
        dy = float(input("  move y: "))
        return [[1, 0, dx], [0, 1, dy], [0, 0, 1]]


print("=== VERTEX TRANSFORMATION CALCULATOR ===")
original = shapes[input("Shape? 1) triangle 2) square 3) rectangle: ")]
total = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]  # identity = does nothing

while True:
    print("\n1) scale 2) rotate 3) reflect 4) shear 5) translate 6) done")
    choice = input("Pick: ")
    if choice == "6":
        break
    m = make_matrix(choice)
    if m is None:
        print("that's not an option")
        continue
    total = multiply(m, total)  # newest step goes on the LEFT (right to left!)

print("\nFinal combined matrix:")
for row in total:
    print([round(n, 2) for n in row])

new = [apply_matrix(total, p) for p in original]
print("\nNew vertices:")
for p in new:
    print((round(p[0], 2), round(p[1], 2)))

det = total[0][0] * total[1][1] - total[0][1] * total[1][0]
print("\nDeterminant:", round(det, 2))
print("Old area:", round(area(original), 2), "| New area:", round(area(new), 2))
print("Area gets multiplied by |determinant|!")
if det < 0:
    print("Determinant is negative so the shape got flipped.")

# draw it (add the first point again at the end to close the shape)
ox = [p[0] for p in original] + [original[0][0]]
oy = [p[1] for p in original] + [original[0][1]]
nx = [p[0] for p in new] + [new[0][0]]
ny = [p[1] for p in new] + [new[0][1]]

plt.plot(ox, oy, "b-o", label="original")
plt.plot(nx, ny, "r-o", label="transformed")
plt.axhline(0, color="black")
plt.axvline(0, color="black")
plt.axis("equal")
plt.grid(True)
plt.legend()
plt.show()
