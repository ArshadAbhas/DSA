from datetime import datetime
from collections import defaultdict

A = ["01-2022", "03-2022"]
B = ["04-2022", "05-2022"]
C = [1000, 1500]

def min_monthly_income(A, B, C):
    def parse_month(s):
        # Convert "MM-YYYY" to an integer key, e.g., 202201 for Jan 2022
        dt = datetime.strptime(s, "%m-%Y")
        return dt.year * 100 + dt.month

    expenses = defaultdict(int)


    for a, b, cost in zip(A, B, C):
        start = parse_month(a)
        end = parse_month(b)
        print(start ,end)
        m = start
        year, month = divmod(m, 100)
        while m <= end:
            expenses[m] += cost

            # increment month
            month += 1
            if month > 12:
                month = 1
                year += 1
            m = year * 100 + month

    return max(expenses.values()) if expenses else 0
print(min_monthly_income(A, B, C))