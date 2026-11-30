import numpy as np
import matplotlib.pyplot as plt


ages = np.random.randint(18,81,1000)
plt.figure(figsize=(10,6))
plt.hist(ages, bins=10,edgecolor='black')
plt.xlabel('Ages')
plt.ylabel('Frequency')
plt.show()