import numpy as np  # Biblioteca para cálculos numéricos

# Importar as funções fornecidas pelo professor
from ig_metrics import load_run, aligned, decompose_series

# Localização dos dados experimentais
pasta = "dados/p4/reno-n2-B100/rep1"

flows, meta = load_run(pasta)  # Carregar os CSVs e metadados
t, X, nomes = aligned(flows)  # Alinhar as medições no tempo

# Mostrar 10 vetores a partir dos 20 segundos
for i in range(2000, 2010):
    print(f"{t[i]:.2f}", X[i])

# Parâmetros do experimento
mu = [1, 1]  # Divisão justa: pesos iguais para os fluxos
BDP = (10 * 10**6 * 0.04) / (1500 * 8)  # BDP em pacotes
c = BDP + 100  # Capacidade teórica em pacotes

# Calcular as três medidas em cada instante
medidas = decompose_series(X, mu, c)

U = medidas["U"]  # Injustiça
I = medidas["I"]  # Ineficiência
D = medidas["D"]  # Divergência de Itakura-Saito

# Calcular o erro da identidade pitagórica
erro = np.abs(D - (U + I))

print("Capacidade:", c)  # Exibir a capacidade
print("Erro máximo:", np.nanmax(erro))  # Exibir o maior erro válido

import matplotlib.pyplot as plt

# Criar três gráficos na mesma figura
fig, axs = plt.subplots(3, 1, figsize=(12, 9), sharex=True)

# Gráfico 1: Injustiça
axs[0].plot(t, np.where(U > 0, U, np.nan), color="blue")
axs[0].set_yscale("log")
axs[0].set_ylabel("U")
axs[0].set_title("Injustiça")
axs[0].grid(True, alpha=0.3)

# Gráfico 2: Ineficiência
axs[1].plot(t, I, color="orange")
axs[1].set_ylabel("I")
axs[1].set_title("Ineficiência")
axs[1].grid(True, alpha=0.3)

# Gráfico 3: Divergência de Itakura-Saito
axs[2].plot(t, D, color="green")
axs[2].set_ylabel("D_IS")
axs[2].set_title("Divergência de Itakura-Saito")
axs[2].set_xlabel("Tempo (s)")
axs[2].grid(True, alpha=0.3)


# Marcar o instante de 67 segundos nos três gráficos
for ax in axs:
    ax.axvline(x=67, color="red", linestyle="--")

# Ajustar o espaçamento
plt.tight_layout()

# Salvar a figura
plt.savefig(pasta + "/p4-decomp-reno-n2-B100.png", dpi=300)

# Ampliar o intervalo entre 65 e 70 segundos
axs[2].set_xlim(65, 70)

# Ajustar o espaçamento
plt.tight_layout()

# Salvar o gráfico ampliado em outro arquivo
plt.savefig(pasta + "/p4-decomp-zoom.png", dpi=300)

# Mudar a injustiça para escala linear
axs[0].set_yscale("linear")

# Mostrar também os valores iguais a zero
axs[0].lines[0].set_ydata(U)

# Colocar a mesma escala vertical nos três gráficos
for ax in axs:
    ax.set_ylim(0, 0.45)

# Traçar uma reta vertical em t = 67 segundos
for ax in axs:
    ax.axvline(x=67.4, color="red", linestyle="--")

# Ajustar o espaçamento
plt.tight_layout()

# Salvar o novo gráfico
plt.savefig(pasta + "/p4-decomp-zoom-linear.png", dpi=300)