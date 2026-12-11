import os
import matplotlib.pyplot as plt

os.makedirs("images", exist_ok=True)

times = ["12:00", "12:05", "12:10", "12:15", "12:20", "12:25"]
cpu = [22.5, 34.0, 18.2, 45.1, 29.3, 25.0]
memory = [60.1, 60.5, 61.0, 62.3, 61.8, 61.5]

plt.figure(figsize=(8, 4))
plt.plot(times, cpu, label="CPU Usage (%)", marker="o", color="red")
plt.plot(times, memory, label="Memory Usage (%)", marker="s", color="blue")
plt.title("System Monitoring Dashboard Preview")
plt.xlabel("Time")
plt.ylabel("Usage (%)")
plt.ylim(0, 100)
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("images/dashboard_preview.png")
print("Mock chart generated successfully at images/dashboard_preview.png")
