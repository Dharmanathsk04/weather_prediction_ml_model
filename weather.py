from sklearn.tree import DecisionTreeClassifier


x = [
    [35, 40],  
    [28, 60], 
    [22, 80], 
    [18, 95],  
    [30, 70],  
    [40, 30], 
    [25, 85], 
    [32, 50],  
]


y = [
    "Sunny",  
    "Cloudy", 
    "Rain",    
    "Storm",  
    "Rain",   
    "Sunny",   
    "Rain",   
    "Sunny"   
]


model = DecisionTreeClassifier()
model.fit(x, y)


temp = int(input("Enter temperature (°C): "))
hum = int(input("Enter humidity (%): "))


prediction = model.predict([[temp, hum]])
print("Weather prediction:", prediction[0])
