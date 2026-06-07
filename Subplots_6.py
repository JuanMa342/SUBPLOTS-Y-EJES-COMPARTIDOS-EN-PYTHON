import matplotlib.pyplot as plt

# Generamos datos de ejemplo
x = [0,1,2,3,4]
y1 = [0,1,4,9,16]
y2 = [0,1,2,3,4]

# Sincronización de los Ejes en Subplots
fig,axs = plt.subplots(2,2,sharex='col',sharey='row')

axs[0,0].plot(x,y1)
axs[0,0].set_title('Gráfico 1')

axs[0,1].plot(x,y2)
axs[0,1].set_title('Gráfico 2')

axs[1,0].plot(x,y1)
axs[1,0].set_title('Gráfico 3')

axs[1,1].plot(x,y2)
axs[1,1].set_title('Gráfico 4')

plt.tight_layout()
plt.show()