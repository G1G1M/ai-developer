from sklearn.linear_model import LinearRegression

hours = [[1], [2], [3], [4]]
scores = [50, 60, 70, 80]

model = LinearRegression()
model.fit(hours, scores)
print("5시간 공부하면:", round(model.predict([[5]])[0]), "점")
