#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"

# Quatro porcentagens de perda e três repetições por valor.
for perda in 0.02 0.1 0.5 2; do
    for rep in 1 2 3; do
        pasta="dados/p5/reno-loss${perda}/rep${rep}"

        # Preserva rodadas existentes e avisa sobre pastas incompletas.
        if [[ -e "$pasta" ]]; then
            for arquivo in metadata.json flow1.csv iperf_flow1.json; do
                if [[ ! -s "$pasta/$arquivo" ]]; then
                    echo "Pasta incompleta: $pasta/$arquivo. Confira antes de repetir." >&2
                    exit 1
                fi
            done
            echo "Dados existentes: $pasta"
            continue
        fi

        echo "Perda: $perda% | Repetição: $rep"
        python3 dumbbell.py --n 1 --cc reno --rtt-ms 100 --bw 50 \
            --buffer 2000 --loss "$perda" --duration 200 --out "$pasta"
    done
done

echo "Parte 5 concluída."
