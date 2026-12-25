Os Jupyter Notebooks são utilizados para analisar os dados experimentais, calcular métricas e gerar
tabelas e gráficos.

**Parte 2**

Buffers de 20 e 100 pacotes sem ping e buffer de 3 pacotes com ping:

```bash
for q in 20 100; do
    sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 20 --bw 1.5 --buffer "$q" --duration 200 --qmon --out "dados/p2/q${q}-sem-ping"
done
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 20 --bw 1.5 --buffer 3 --duration 200 --qmon --ping --out dados/p2/q3
```

**Parte 4**

Tres repeticoes, com 150 segundos apos o inicio do segundo fluxo:

```bash
for rep in 1 2 3; do
    sudo python3 dumbbell.py --n 2 --cc reno --rtt-ms 40 --bw 10 --buffer 100 --stagger 15 --duration 150 --out "dados/p4/reno-n2-B100/rep${rep}"
done
```

**Parte 5**

Quatro porcentagens de perda (0,02%, 0,1%, 0,5% e 2%), com três repetições para cada uma.

```bash
# Perda de 0,02%
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 100 --bw 50 --buffer 2000 --loss 0.02 --duration 200 --out dados/p5/reno-loss0.02/rep1
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 100 --bw 50 --buffer 2000 --loss 0.02 --duration 200 --out dados/p5/reno-loss0.02/rep2
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 100 --bw 50 --buffer 2000 --loss 0.02 --duration 200 --out dados/p5/reno-loss0.02/rep3

# Perda de 0,1%
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 100 --bw 50 --buffer 2000 --loss 0.1 --duration 200 --out dados/p5/reno-loss0.1/rep1
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 100 --bw 50 --buffer 2000 --loss 0.1 --duration 200 --out dados/p5/reno-loss0.1/rep2
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 100 --bw 50 --buffer 2000 --loss 0.1 --duration 200 --out dados/p5/reno-loss0.1/rep3

# Perda de 0,5%
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 100 --bw 50 --buffer 2000 --loss 0.5 --duration 200 --out dados/p5/reno-loss0.5/rep1
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 100 --bw 50 --buffer 2000 --loss 0.5 --duration 200 --out dados/p5/reno-loss0.5/rep2
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 100 --bw 50 --buffer 2000 --loss 0.5 --duration 200 --out dados/p5/reno-loss0.5/rep3

# Perda de 2%
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 100 --bw 50 --buffer 2000 --loss 2 --duration 200 --out dados/p5/reno-loss2/rep1
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 100 --bw 50 --buffer 2000 --loss 2 --duration 200 --out dados/p5/reno-loss2/rep2
sudo python3 dumbbell.py --n 1 --cc reno --rtt-ms 100 --bw 50 --buffer 2000 --loss 2 --duration 200 --out dados/p5/reno-loss2/rep3
```

Para executar a Parte 5 com proteção contra sobrescrita dos dados existentes, utilize `sudo ./run_p5.sh`.

## Licenças

- Código: MIT.
- Dados experimentais: CC BY 4.0.
  Consulte o arquivo `dados/LICENSE.md`.
