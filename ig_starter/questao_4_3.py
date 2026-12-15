from ig_metrics import load_run, detect_backoffs

# Localização dos dados experimentais
pasta = "dados/p4/reno-n2-B100/rep1"

# Carregar os dados dos fluxos
flows, meta = load_run(pasta)

eventos = []  # Lista de reduções dos dois fluxos
delta = 0.25  # Tolerância temporal em segundos

for nome, df in flows.items():  # Percorrer os dois fluxos

    t = df["t_s"]  # Tempos
    cwnd = df["cwnd_pkts"]  # Janelas
    ssthresh = df["ssthresh_pkts"]  # Limiares

    # Detectar reduções e possíveis timeouts
    reducoes, timeouts = detect_backoffs(t, cwnd, ssthresh)

    for instante in reducoes: # Percorre os instantes de redução
        eventos.append((instante, nome)) # Guarda o instante e o nome do fluxo

    print(nome)  # Nome do fluxo
    print("Reduções:", reducoes)
    print("Quantidade de reduções:", len(reducoes))
    print("Timeouts:", timeouts)

eventos.sort()  # Ordena as reduções pelo tempo
# print(eventos)  # Mostra a lista ordenada

grupos = []  # Lista que armazenará os grupos de reduções

for instante, nome in eventos:  # Percorre as reduções em ordem temporal

    if len(grupos) == 0:  # Se ainda não existe nenhum grupo
        grupos.append([(instante, nome)])  # Cria o primeiro grupo
    else:  # Se já existe algum grupo
        inicio = grupos[-1][0][0]  # Tempo inicial do último grupo
        if instante - inicio <= delta:  # Se está dentro da tolerância
            grupos[-1].append((instante, nome))  # Adiciona ao último grupo
        else:  # Se está fora da tolerância
            grupos.append([(instante, nome)])  # Cria um novo grupo

for grupo in grupos:  # Percorre os grupos de reduções
    print(grupo)  # Mostra cada grupo em uma linha


for nome, df in flows.items():  # Percorre os fluxos
    print(nome, "RTT médio:", df["srtt_ms"].mean(), "ms")