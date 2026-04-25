import requests
import matplotlib.pyplot as plt

# Lấy dữ liệu từ API /summary
resp = requests.get("http://localhost:8000/summary")
data = resp.json()["summary"]

urls = [row[0] for row in data]
up_counts = [row[1] for row in data]
down_counts = [row[2] for row in data]

# Tạo figure với 2 subplot (Pie + Bar)
fig, axes = plt.subplots(1, 2, figsize=(14,6))

# --- Biểu đồ tròn (Pie chart) cho URL đầu tiên ---
url, up, down, total, uptime_percent = data[0]
axes[0].pie([up, down],
            labels=["Работает", "Не работает"],
            colors=["#4CAF50", "#F44336"],
            autopct="%1.1f%%",
            startangle=90,
            wedgeprops={"edgecolor":"black"})
axes[0].set_title(f"Доступность: {url}", fontsize=13, fontweight="bold")

# --- Biểu đồ cột chồng (Bar chart) cho tất cả URL ---
x = range(len(urls))
bars_up = axes[1].bar(x, up_counts, label="Работает", color="#4CAF50", edgecolor="black")
bars_down = axes[1].bar(x, down_counts, bottom=up_counts, label="Не работает", color="#F44336", edgecolor="black")

# Thêm nhãn phần trăm uptime trên cột
for i, (up, down) in enumerate(zip(up_counts, down_counts)):
    total = up + down
    if total > 0:
        percent = up / total * 100
        axes[1].text(i, up+down+0.5, f"{percent:.1f}%", ha="center", fontsize=9, fontweight="bold")

axes[1].set_xticks(x)
axes[1].set_xticklabels(urls, rotation=30, ha="right", fontsize=9)
axes[1].set_ylabel("Количество проверок", fontsize=11)
axes[1].set_title("Статистика доступности по URL", fontsize=13, fontweight="bold")
axes[1].legend(fontsize=9)
axes[1].grid(axis="y", linestyle="--", alpha=0.6)

plt.tight_layout()
plt.savefig("summary_combined.png", dpi=150)
print("Biểu đồ đã lưu thành summary_combined.png")
