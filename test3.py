import matplotlib.pyplot as plt
import sqlite3

def get_data(start_date, end_date):
    con = sqlite3.connect('data.db')
    cur = con.cursor()
    cur.execute("SELECT * FROM data WHERE date BETWEEN ? AND ? ORDER BY date ", (start_date, end_date))
    res = cur.fetchall()
    con.close()
    dates = [res[i][0] for i in range(len(res))]
    prices = [res[i][1] for i in range(len(res))]
    return dates, prices


def grafic(dates , prices, file_name="fiyatlar.png"):
    plt.figure(figsize=(8, 6))
    plt.plot(dates[::100], prices[::100],marker='o', color='r', linestyle='--')
    
    plt.title('Dolar Fiyatları')
    plt.xlabel('Tarihler')
    plt.ylabel('Fiyatlar')
    plt.grid(True)
    plt.savefig(file_name)
    plt.close()
    return file_name

dates, prices = get_data("2018","2020")
file_name = grafic(dates=dates,prices=prices)
print(f"dosya surada:{file_name}")