import matplotlib.pyplot as plt
import random

random_numbers = [random.randint(1, 100) for _ in range(10)]

plt.figure(figsize=(8, 6))
plt.plot(range(1, 11), random_numbers, marker='o', color='r', linestyle='--')
plt.title('Rastgele Sayılar Grafiği')
plt.xlabel('İndeks')
plt.ylabel('Değer')
plt.grid(True)
plt.show()