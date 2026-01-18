import matplotlib.pyplot as plt
import random


def grafic(days, temp_day, temp_n ,file_name="sicaklik.png"):
    plt.figure(figsize=(8, 6))
    plt.plot(days, temp_day,marker='o', color='r', linestyle='--')
    plt.plot(days, temp_n,marker='o', color='b', linestyle='--')
    plt.title('Haftanın sıcaklıkları')
    plt.xlabel('Haftanın Günleri')
    plt.ylabel('Sıcaklık')
    plt.grid(True)
    plt.savefig(file_name)
    plt.close()
    return file_name


degrees_day = [random.randint(10,25) for i in range(7)]
degrees_n = [random.randint(5,10) for i in range(7)]

days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
file_name =grafic(days,degrees_day, degrees_n )
print(f"grafik surada: {file_name}")