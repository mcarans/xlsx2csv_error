import csv

# Open the CSV file
with open('test_0.8.4.csv', 'r') as f:
    reader = csv.reader(f)
    rows = list(reader)

# The header is in the second row (index 1)
header_row = rows[1]

# Find the index of the column "% of Missing Indicators"
col_index = header_row.index("% of Missing Indicators")

# The first actual country data is in the fourth row (index 3)
value_old = rows[3][col_index]


# Open the CSV file
with open('test_0.8.6.csv', 'r') as f:
    reader = csv.reader(f)
    rows = list(reader)

# The header is in the second row (index 1)
header_row = rows[1]

# Find the index of the column "% of Missing Indicators"
col_index = header_row.index("% of Missing Indicators")

# The first actual country data is in the fourth row (index 3)
value_new = rows[3][col_index]

print(f"First value for xlsx2csv 0.8.4 is {value_old}. Casting to float gives: {float(value_old)}")
print(f"First value for xlsx2csv 0.8.6 is {value_new}. Casting to float gives:")
float(value_new)
