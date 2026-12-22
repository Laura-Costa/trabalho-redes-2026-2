#!/usr/bin/env python3

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from ig_metrics import load_run

# Pasta do experimento da questão 4.1
pasta = Path("dados/p4/reno-n2-B100/rep1")

# Carrega os dados dos dois fluxos
flows, meta = load_run(str(pasta))

# Cria o gráfico
fig, ax = plt.subplots(figsize=(9, 4.2))

# Plota as janelas dos dois fluxos
for nome, df in flows.items():
    ax.plot(df["t_s"], df["cwnd_pkts"], lw=0.9,
            label=f"{nome} (reno, 40 ms)")

# Marca os instantes escolhidos na análise visual
for instante in [29, 67, 114]:
    ax.axvline(instante, color="tab:red", linestyle="--", lw=1.2)
    ax.text(instante, 1.02, f"{instante} s",
            transform=ax.get_xaxis_transform(),
            ha="center", va="bottom", color="tab:red", fontsize=9)

# Configura os eixos e a legenda
ax.set_xlabel("tempo (s)")
ax.set_ylabel("cwnd (pacotes)")
ax.grid(alpha=0.3)
ax.legend(loc="upper right", fontsize=8)
fig.suptitle("C=10 Mb/s, B=100 pacotes", fontsize=11)
fig.tight_layout(rect=[0, 0, 1, 0.92])

# Salva no mesmo caminho utilizado no relatório
saida = pasta / "p4-cwnd-reno-n2-B100.png"
fig.savefig(saida, dpi=150)
plt.close(fig)

print(f"Gráfico gravado em {saida}")
