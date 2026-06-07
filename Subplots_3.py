import matplotlib.pyplot as plt

# Generamos datos de ejemplo
x = [0,1,2,3,4]
y1 = [0,1,4,9,16]
y2 = [0,1,2,3,4]

# Ajuste de Espaciado entre Subplots
fig,axs = plt.subplots(2,2)
fig.subplots_adjust(hspace=0.4,wspace=0.4) # Ajuste de espacio horizontal y vertical

for i in range(2):
    for j in range(2):
        axs[i,j].plot(x,y1)
        axs[i,j].set_title(f'Gráfico {i*2+j+1}')

plt.show()