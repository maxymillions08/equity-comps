from edgar import Company

mcd = Company("MCD")
filing =mcd.latest("10-K")
print(filing)

xbrl = filing.xbrl()
statement = xbrl.statements.income_statement()
print(statement)