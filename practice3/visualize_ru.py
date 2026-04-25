import requests
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime

# --- 1. Biểu đồ tổng hợp từ /summary ---
resp = requests.get("http://localhost:8000/summary")
summary_data = resp.json()["summary"]

urls = [row[0] for row in summary_data]
up_counts = [row[1] for row in summary_data]
down_counts = [row[2] for row in summary_data]

plt.figure(figsize=(10,6))
x = range(len(urls))
plt.bar(x, up_counts, label="Работает", color="#4CAF50", edgecolor="black")
plt.bar(x, down_counts, bottom=up_counts, label="Не работает", color="#F44336", edgecolor="black")

plt.xticks(x, urls, rotation=30, ha="right", fontsize=10)
plt.ylabel("Количество проверок", fontsize=12)
plt.title("Статистика доступности по URL", fontsize=14, fontweight="bold")
plt.legend(fontsize=10)
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.tight_layout()
plt.savefig("summary_chart.png", dpi=150)

# --- 2. Biểu đồ lịch sử từ /history ---
resp = requests.get("http://localhost:8000/history?url_id=8&from=2026-04-25T18:40:00&to=2026-04-25T18:42:00")
history_data = resp.json()["history"]

times = [datetime.fromisoformat(row[1]) for row in history_data]
statuses = [1 if row[0] == "up" else 0 for row in history_data]

plt.figure(figsize=(10,5))
plt.plot(times, statuses, marker="o", linestyle="-", color="#2196F3", linewidth=2, markersize=6)

plt.yticks([0, 1], ["Не работает", "Работает"], fontsize=11)
plt.xlabel("Время проверки", fontsize=12)
plt.ylabel("Состояние", fontsize=12)
plt.title("История доступности (URL 8)", fontsize=14, fontweight="bold")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("history_chart.png", dpi=150)

# --- 3. Bảng dữ liệu từ /list ---
resp = requests.get("http://localhost:8000/list")
list_data = resp.json()["urls"]

df = pd.DataFrame(list_data, columns=["ID", "URL"])
print("Список зарегистрированных URL:")
print(df.to_string(index=False))

# --- 4. Kết quả từ /delete ---
resp = requests.delete("http://localhost:8000/delete?url_id=9")
print("Результат удаления:")
print(resp.json())
