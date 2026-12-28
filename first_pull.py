from edgar import Company

mcd = Company("CMG")
income = mcd.income_statement(periods=5)

print(income)