import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 12, 100)
y = x**0.5 + x**(1/3) + 1.1

plt.plot(x, y, 'b-', label='y=sqrt(x)+cbrt(x)+1.1')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.title('Графік функції')
plt.legend()

plt.savefig('grafik.png', dpi=300)
plt.show()
