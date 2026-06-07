import matplotlib.pyplot as plt

# Generamos datos de ejemplo
x = [0,1,2,3,4]
y1 = [0,1,4,9,16]
y2 = [0,1,2,3,4]

# Ejemplo Avanzado con Subplots y Ejes Compartidos
fig,axs = plt.subplots(2,2,sharex=True,sharey=True)
fig.suptitle('Ejemplo Avanzado con Subplots y Ejes Compartidos')

for i in range(2):
    for j in range(2):
        axs[i,j].plot(x,y1 if (i+j)%2==0 else y2)
        axs[i,j].set_title(f'Gráfico {i*2+j+1}')

plt.tight_layout()
plt.show()