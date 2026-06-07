import matplotlib.pyplot as plt

# Generamos datos de ejemplo
x = [0,1,2,3,4]
y1 = [0,1,4,9,16]
y2 = [0,1,2,3,4]

# Uso de "plt.subplot" para crear Subplots
plt.subplot(2,1,1) # (nrows,ncols,index)
plt.plot(x,y1)
plt.title('Gráfico 1')

plt.subplot(2,1,2)
plt.plot(x,y2)
plt.title('Gráfico 2')
plt.tight_layout()
plt.show()