# Parte 4 — Decomposição pitagórica

Todos os comandos devem ser executados
a partir da pasta ig_starter.

## Questão 4.1

### Coleta dos dados

```bash
sudo python3 dumbbell.py --n 2 --cc reno --rtt-ms 40 --bw 10 --buffer 100 --stagger 15 --duration 150 --out dados/p4/reno-n2-B100/rep1
```

### Geração do gráfico

```bash
python3 plot_cwnd.py dados/p4/reno-n2-B100/rep1 -o dados/p4/reno-n2-B100/rep1/p4-cwnd-reno-n2-B100.png
```
