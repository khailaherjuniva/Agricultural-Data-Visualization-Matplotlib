# Diagram Kontur
import matplotlib.pyplot as plt
import numpy as np

# Data
n = np.linspace(-3.0, 3.0, 100)

x,y = np.meshgrid(n,n)
z = np.sqrt(x**2 + y**2)

print(x.shape)
print(y.shape)
print(z.shape)

# Membuat plot kontur
plt.contour(x,y,z)
plt.colorbar()

plt.title('Countour Plot')
plt.xlabel('Sumbu x')
plt.ylabel('Sumbu y')

plt.show()