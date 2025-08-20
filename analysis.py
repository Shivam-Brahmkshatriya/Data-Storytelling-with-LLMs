import matplotlib.pyplot as plt

# Quarterly data
quarters = ["Q1", "Q2", "Q3", "Q4"]
retention_rates = [69.53, 69.97, 73.77, 73.20]
industry_target = 85
average_retention = sum(retention_rates) / len(retention_rates)

print(f"Average Retention Rate: {average_retention:.2f}")

# Plot
plt.plot(quarters, retention_rates, marker='o', label="Company Retention Rate")
plt.axhline(y=industry_target, color='r', linestyle='--', label="Industry Target (85%)")
plt.title("Customer Retention Rate - 2024 Quarterly Data")
plt.xlabel("Quarter")
plt.ylabel("Retention Rate (%)")
plt.legend()
plt.grid(True)
plt.savefig("retention_trend.png")
plt.show()
