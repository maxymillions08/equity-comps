from edgar import Company
import matplotlib.pyplot as plt

ticker = "MCD"
company = Company(ticker)

df = company.income_statement(periods=5, as_dataframe=True)

years = ["FY 2025", "FY 2024", "FY 2023", "FY 2022", "FY 2021"]

revenue = df.loc["Revenues", years]
operating_income = df.loc["OperatingIncomeLoss", years]
net_income = df.loc["NetIncomeLoss", years]

operating_margin = (operating_income / revenue * 100).astype(float).round(1)
net_margin = (net_income / revenue * 100).astype(float).round(1)

print("Operating Margin (%)")
print(operating_margin)
print("Net margin (%)")
print(net_margin) 

chart_years = years[::-1]

fig, ax1 = plt.subplots(figsize=(8, 5))
ax1.bar(chart_years, (revenue[chart_years] / 1e9).astype(float), color="lightgray")
ax1.set_ylabel("Revenue ($ billions)")

ax2 = ax1.twinx()
ax2.plot(chart_years, operating_margin[chart_years], marker="o", label="Operating margin")
ax2.plot(chart_years, net_margin[chart_years], marker="o", label="Net margin")
ax2.set_ylabel("Margin (%)")
ax2.set_ylim(0, 60)
ax2.legend(loc="lower right")

ax1.set_title("McDonald's: revenue and margins, FY2021–FY2025")
fig.tight_layout()
fig.savefig("mcd_margins.png", dpi=150)