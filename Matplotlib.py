import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import numpy as np

x = np.array(range(1,13)).reshape(-1,1)
y = np.array([12,19,14,20,23,30,28,35,40,38,42,50])

model = LinearRegression()
model.fit(x,y)
predictie = model.predict(x)

plt.scatter(x,y , color='blue', label= "Valori")

plt.plot(x,predictie, color='red')

x_max = max(x)
y_max = max(y)
plt.scatter(x_max,y_max, color='Red',marker= "x",label= "Valoare maxima")

plt.title("Reprezentare Grafica a Vanzarilor")
plt.xlabel("Lunile anului(Ianuarie-Decembrie)")
plt.ylabel("Vanzari (€ mii)")
plt.grid(True)
plt.legend()

plt.savefig("grafic_vanzari.png", dpi = 300)
plt.show()

