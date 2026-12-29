import pandas as pd

data = pd.DataFrame({"day": ["Mon", "Tue", "Wed"], "hours": [2, 3, 4]})
print(data)
print("합계:", data["hours"].sum())
