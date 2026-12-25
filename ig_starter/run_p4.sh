#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"

# Três repetições com dois fluxos Reno e buffer de 100 pacotes.
for rep in 1 2 3; do
    pasta="dados/p4/reno-n2-B100/rep${rep}"

    # Preserva rodadas existentes e avisa sobre pastas incompletas.
    if [[ -e "$pasta" ]]; then
        for arquivo in metadata.json flow1.csv flow2.csv iperf_flow1.json iperf_flow2.json; do
            if [[ ! -s "$pasta/$arquivo" ]]; then
                echo "Pasta incompleta: $pasta/$arquivo. Confira antes de repetir." >&2
                exit 1
            fi
        done
        echo "Dados existentes: $pasta"
        continue
    fi

    echo "Repetição $rep"
    python3 dumbbell.py --n 2 --cc reno --rtt-ms 40 --bw 10 \
        --buffer 100 --stagger 15 --duration 150 --out "$pasta"
done

echo "Parte 4 concluída."
