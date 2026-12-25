#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"

# Gera os gráficos em arquivos, sem abrir janelas.
export MPLBACKEND=Agg

# Parte 2: janela, fila e RTT do ping.
for q in 100 20 3; do
    pasta="dados/p2/q${q}"
    for arquivo in flow1.csv metadata.json queue.csv ping.txt; do
        if [[ ! -s "$pasta/$arquivo" ]]; then
            echo "Dado necessário ausente: $pasta/$arquivo" >&2
            exit 1
        fi
    done
    python3 plot_cwnd.py "$pasta" -o "$pasta/p2-q${q}.png"
done

# Zoom adicional, caso o programa antigo esteja na pasta.
if [[ -f plot_cwnd_zoom.py ]]; then
    python3 plot_cwnd_zoom.py dados/p2/q3 -o dados/p2/q3/p2-q3-zoom.png
fi

# Reutiliza apenas os Notebooks de análise que geram figuras.
# Não executa o Notebook de experimentos nem altera os arquivos ipynb.
python3 - <<'PY'
import json
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

# Fecha as figuras que seriam exibidas no Notebook.
plt.show = lambda *args, **kwargs: plt.close("all")

notebooks = [
    "questao_2_4.ipynb",
    "questao_4_1.ipynb",
    "questao_4_2.ipynb",
    "questao_5_1.ipynb",
    "questao_5_2.ipynb",
]

for nome in notebooks:
    print(f"Gerando figuras: {nome}", flush=True)
    caminho = Path(nome)
    notebook = json.loads(caminho.read_text(encoding="utf-8"))
    variaveis = {"__name__": "__main__", "__file__": str(caminho)}

    # Em novas rodadas, a janela pode nunca cair abaixo do BDP.
    if nome == "questao_2_4.ipynb":
        df = pd.read_csv("dados/p2/q3/flow1.csv")
        trecho = df[df["t_s"].between(50, 180)]
        if trecho.empty:
            raise RuntimeError("Não há medições de q=3 entre 50 e 180 s.")
        if not (trecho["cwnd_pkts"] < 2.5).any():
            tempo = float(trecho.loc[trecho["cwnd_pkts"].idxmin(), "t_s"])
            plt.figure(figsize=(10, 4))
            plt.plot(df["t_s"], df["cwnd_pkts"], label="TCP Reno")
            plt.axhline(2.5, color="red", linestyle="--", label="BDP = 2,5 pacotes")
            plt.xlim(tempo - 0.5, tempo + 0.5)
            plt.xlabel("Tempo (s)")
            plt.ylabel("Janela (pacotes)")
            plt.title("Reno – nenhuma medição abaixo do BDP entre 50 e 180 s")
            plt.legend()
            plt.grid(alpha=0.3)
            plt.savefig("dados/p2/q3/p2-q3-zoom-abaixo-bdp.png",
                        dpi=300, bbox_inches="tight")
            plt.close("all")
            print("Atenção: nesta rodada, não houve janela abaixo do BDP.")
            continue

    # Executa as células Python em ordem, usando os dados já coletados.
    for numero, celula in enumerate(notebook["cells"], start=1):
        if celula["cell_type"] == "code":
            codigo = "".join(celula["source"])
            exec(compile(codigo, f"{nome}, célula {numero}", "exec"), variaveis)
    plt.close("all")
PY

# Confere se todos os gráficos do relatório foram gerados.
for figura in \
    dados/p2/q100/p2-q100.png \
    dados/p2/q20/p2-q20.png \
    dados/p2/q3/p2-q3-zoom-abaixo-bdp.png \
    dados/p4/reno-n2-B100/rep1/p4-cwnd-reno-n2-B100.png \
    dados/p4/reno-n2-B100/rep1/p4-decomp-reno-n2-B100.png \
    dados/p5/p5-scaling.png \
    dados/p5/p5-dentes-serra.png; do
    if [[ ! -s "$figura" ]]; then
        echo "Figura não gerada: $figura" >&2
        exit 1
    fi
done

echo "Gráficos gerados a partir dos dados existentes."
