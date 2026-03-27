import numpy as np
import matplotlib.pyplot as plt

# preparação dos dados
data = np.loadtxt("valor_venal.csv", delimiter=',', skiprows=1, encoding='utf8')
area = data[:, 1]
valor = data[:, 7]

# ajuste do modelo linear
m, b = np.polyfit(area, valor, 1)
plt.figure(figsize=(10, 6))

# gráfico com resultados
plt.scatter(area, valor, label='Imóveis')

x_line = np.linspace(min(area), max(area), 100)
y_line = m * x_line + b

# descomente para mostrar o resultado do ajuste linear
#plt.plot(x_line, y_line, color='red', linewidth=2, label=f'Ajuste Linear (y = {m:.2f}x {b:+.2f})')

plt.title('Área vs Valor Venal', fontsize=14)
plt.xlabel('Área (m²)', fontsize=12)
plt.ylabel('Valor Venal (R$)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend(fontsize=10)

# plotar
plt.tight_layout()
plt.show()