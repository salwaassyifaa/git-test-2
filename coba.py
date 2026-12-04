
import numpy as np
import matplotlib.pyplot as plt

# Definisi fungsi
def f(x):
    return x**3 + 2*x**2 - 5*x + 3

# Titik yang ingin dihitung gradiennya
x0 = 2

# Interval kecil
h = 0.001

# Menghitung gradien numerik
gradient = (f(x0 + h) - f(x0 - h)) / (2 * h)

# Nilai fungsi pada titik tersebut
y0 = f(x0)

print(f"Titik x       : {x0}")
print(f"Nilai f(x)    : {y0}")
print(f"Gradien       : {gradient:.6f}")

# Visualisasi
x = np.linspace(-1, 4, 200)
y = f(x)

# Garis singgung
tangent = gradient * (x - x0) + y0

plt.figure(figsize=(10, 6))
plt.plot(x, y, label='f(x)', linewidth=2)
plt.plot(x, tangent, '--', label='Garis singgung')
plt.scatter(x0, y0, color='red', s=80, label='Titik analisis')

plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Gradien Fungsi pada Titik x = 2')
plt.legend()
plt.grid()
plt.show()
