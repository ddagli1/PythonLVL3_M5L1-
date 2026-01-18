# Grafikler oluşturmak için matplotlib.pyplot kütüphanesini içe aktarma
import matplotlib.pyplot as plt
# Rastgele sayılar üretmek için random kütüphanesini içe aktarma
import random

# 10 rastgele sayıdan oluşan bir liste oluştur.
# Bu listedeki her sayı 1 ile 100 arasındadır.
# random modülündeki randint metodu, belirtilen aralıkta rastgele bir sayı üretmek için kullanılır.
# 'for _ in range(10)' yapısı bu işlemi 10 kez tekrarlar, bu da bize 10 sayı verir.
random_numbers = [random.randint(1, 100) for i in range(10)]
print(random_numbers)

# Grafiğin boyutlarını ayarlama (8 inç genişlik, 6 inç yükseklik)
plt.figure(figsize=(8, 6))

# Bir çizgi grafiği oluşturma: X ekseni 1'den 10'a kadar olan sayıları, Y ekseni rastgele sayıları temsil eder
# marker='o' her değerin yuvarlak bir işaretle belirtileceği anlamına gelir
# color='r' çizgi rengini kırmızı olarak ayarlar
# linestyle='--' çizgi stilini belirler (bizim durumumuzda kesikli çizgi)
plt.plot(range(1, 11), random_numbers, marker='o', color='r', linestyle='--')

# Grafiğin başlığını belirleme
plt.title('Rastgele Sayılar Grafiği')

# X ekseni için bir isim belirleme
plt.xlabel('İndeks')

# Y ekseni için bir isim belirleme
plt.ylabel('Değer')

# Verilerin daha kolay algılanması için grafikte bir ızgara etkinleştirme
plt.grid(True)
plt.savefig("random_numbers_plot.png")
# Grafiği gösterme
plt.show()

