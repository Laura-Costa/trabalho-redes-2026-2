#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"

# Executa uma rodada apenas se seus dados ainda não existirem.
rodada() {
    local q="$1"
    local ping="$2"
    local pasta="dados/p2/q${q}"
    local -a opcoes=(--qmon)
    local -a arquivos=(metadata.json flow1.csv iperf_flow1.json queue.csv)

    if [[ "$ping" == "com" ]]; then
        opcoes+=(--ping)
        arquivos+=(ping.txt)
    else
        pasta+="-sem-ping"
    fi

    if [[ -e "$pasta" ]]; then
        for arquivo in "${arquivos[@]}"; do
            if [[ ! -s "$pasta/$arquivo" ]]; then
                echo "Pasta incompleta: $pasta/$arquivo. Confira antes de repetir." >&2
                exit 1
            fi
        done
        echo "Dados existentes: $pasta"
        return
    fi

    echo "Executando: $pasta"
    python3 dumbbell.py --n 1 --cc reno --rtt-ms 20 --bw 1.5 \
        --buffer "$q" --duration 200 "${opcoes[@]}" --out "$pasta"
}

# Experimentos com ping.
for q in 100 20 3; do
    rodada "$q" com
done

# Experimentos adicionais sem ping.
for q in 20 100; do
    rodada "$q" sem
done

echo "Parte 2 concluída."
