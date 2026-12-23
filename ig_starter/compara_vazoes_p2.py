import json

# Tamanhos de buffer utilizados nos experimentos
buffers = [100, 20, 3]

for q in buffers:

    # Caminho do arquivo de resultados do experimento
    caminho = f"dados/p2/q{q}/iperf_flow1.json"

    # Leitura dos dados gerados pelo iperf3
    with open(caminho, "r") as arquivo:
        dados = json.load(arquivo)

    # Vazão média recebida em bits por segundo
    vazao = dados["end"]["sum_received"]["bits_per_second"]

    # Conversão de bits/s para Mb/s
    vazao = vazao / 10**6

    # Exibição do resultado
    print(f"q={q}: vazao = {vazao:.4f} Mb/s")