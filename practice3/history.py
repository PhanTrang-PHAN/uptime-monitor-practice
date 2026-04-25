import requests
import matplotlib.pyplot as plt
from datetime import datetime

resp = requests.get("http://localhost:8000/history?url_id=8&from=2026-04-25T18:40:00&to=2026-04-25T18:42:00")
data = resp.json()["history"]

times = [datetime.fromisoformat(row[1]) for row in data]
statuses = [1 if row[0] == "up" else 0 for row in data]

plt.figure(figsize=(10,5))
plt.plot(times, statuses, marker="o", linestyle="-", color="#2196F3", linewidth=2, markersize=6)

plt.yticks([0, 1], ["Не работает", "Работает"], fontsize=11)
plt.xlabel("Время проверки", fontsize=12)
plt.ylabel("Состояние", fontsize=12)
plt.title("История доступности (URL 8)", fontsize=14, fontweight="bold")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("history_chart.png", dpi=150)
