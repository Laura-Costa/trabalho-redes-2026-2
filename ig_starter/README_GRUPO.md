# Trabalho de Redes de Computadores — 2026/2

```bash
cd ~/Desktop/trabalho-redes-2026-2/ig_starter
```

## Parte 1 — Configuração do ambiente

```bash
sudo apt update
sudo apt install mininet openvswitch-switch openvswitch-testcontroller iperf iperf3 ethtool git python3-numpy python3-pandas python3-matplotlib
sudo modprobe sch_netem
sudo modprobe sch_red
sudo modprobe tcp_scalable
sudo sysctl -w net.ipv4.tcp_no_metrics_save=1
sysctl net.ipv4.tcp_available_congestion_control
```

## Parte 2 — Bufferbloat

Experimentos com buffers de 100 e 20 pacotes e geração dos gráficos:

```bash
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 20 --bw 1.5 --buffer 100 --duration 200 --qmon --ping --out dados/p2/q100
python3 plot_cwnd.py dados/p2/q100 -o dados/p2/q100/p2-q100.png

sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 20 --bw 1.5 --buffer 20 --duration 200 --qmon --ping --out dados/p2/q20
python3 plot_cwnd.py dados/p2/q20 -o dados/p2/q20/p2-q20.png
```

### 2.1 — Localização do buffer e do atraso

```bash
cat dados/p2/q100/metadata.json
```

### 2.2 — RTT médio e desvio padrão

Calculados por `plot_cwnd.py`, utilizando os arquivos `ping.txt`.

```bash
head -n 10 dados/p2/q100/ping.txt
```

```bash
python3 - <<'PY'
from plot_cwnd import load_ping

for q in (20, 100):
    df = load_ping(f"dados/p2/q{q}/ping.txt", 0)
    print(f"Buffer {q}: RTT máximo = {df['rtt_ms'].max()} ms")
PY
```

```bash
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 20 --bw 1.5 --buffer 20 --duration 200 --qmon --out dados/p2/q20-sem-ping
PY
```

### 2.3 — Pico e vale da janela

```bash
python3 - <<'PY'
import pandas as pd
for q in (100, 20):
    d = pd.read_csv(f'dados/p2/q{q}/flow1.csv')
    w = d.loc[d.t_s.between(50, 180), 'cwnd_pkts']
    print(q, 'Vale:', w.min(), 'Pico:', w.max())
PY
```

### 2.4 — Buffer mínimo e vazão

```bash
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 20 --bw 1.5 --buffer 3 --duration 200 --qmon --ping --out dados/p2/q3
python3 plot_cwnd.py dados/p2/q3 -o dados/p2/q3/p2-q3.png
python3 plot_cwnd_zoom.py dados/p2/q3 -o dados/p2/q3/p2-q3-zoom.png
```

Cálculo da vazão a partir dos dados do iperf3:

```bash
python3 - <<'PY'
import json
for q in (100, 20, 3):
    with open(f'dados/p2/q{q}/iperf_flow1.json') as f:
        d = json.load(f)
    print(q, d['end']['sum_received']['bits_per_second']/10**6, 'Mb/s')
PY
```

## Parte 3 — Injustiça e ineficiência

### 3.1 — Verificação dos cálculos

```bash
python3 questao_3_1.py
```

### 3.2 — Redução da injustiça por ciclo

Demonstração feita no relatório, sem comando separado confirmado.

## Parte 4 — Dois fluxos Reno

### 4.1 — Experimento e gráfico das janelas

```bash
sudo python3 dumbbell.py --n 2 --cc reno --rtt-ms 40 --bw 10 --buffer 100 --stagger 15 --duration 150 --out dados/p4/reno-n2-B100/rep1
python3 plot_cwnd.py dados/p4/reno-n2-B100/rep1 -o dados/p4/reno-n2-B100/rep1/p4-cwnd-reno-n2-B100.png
python3 plot_cwnd_4_1.py
```

O último comando gera a versão com marcações, substituindo a figura original.

### 4.2 — Decomposição pitagórica

```bash
python3 questao_4_2.py
```

### 4.3 — Detecção das perdas

Implementação de `detect_backoffs()` em `ig_metrics.py`.

```bash
python3 questao_4_3.py
```

### 4.4 — Repetições e razão da injustiça entre ciclos

Verificar quais pastas já existem:

```bash
ls dados/p4/reno-n2-B100
```

Realização da segunda e da terceira repetição:

```bash
sudo python3 dumbbell.py --n 2 --cc reno --rtt-ms 40 --bw 10 --buffer 100 --stagger 15 --duration 150 --out dados/p4/reno-n2-B100/rep2
sudo python3 dumbbell.py --n 2 --cc reno --rtt-ms 40 --bw 10 --buffer 100 --stagger 15 --duration 150 --out dados/p4/reno-n2-B100/rep3
```

Cálculo da razão média por ciclo e do intervalo de confiança de 95%:

```bash
python3 questao_4_4.py
```

## Parte 5 — Leis de escala janela × perda

### Experimentos (a executar)

Quatro porcentagens de perda (0,02%, 0,1%, 0,5% e 2%), três repetições por valor, RTT de 100 ms, gargalo de 50 Mb/s, buffer de 2000 pacotes e duração de 200 s.

Executar o programa `run_p5.py` na pasta `ig_starter`:

```bash
sudo python3 run_p5.py
```

O programa executa as 12 rodadas em sequência e grava os dados em `dados/p5/reno-loss<porcentagem>/rep<numero>`. Tempo estimado: 40 minutos. Não sobrescreve pastas existentes.

### 5.1 — Janela média e expoente (pendente)

### 5.2 — Contagem de perdas (pendente)

## Parte 6 — Bônus pendentes
