from edgar import Company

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