from edgar import Company

mcd = Company("MCD")
income = mcd.income_statement(periods=5)

print(income)