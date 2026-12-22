from ig_metrics import load_run, detect_backoffs, aligned, unfairness
import numpy as np

def detectar_quedas_graduais(t, cwnd):

    t = np.asarray(t)
    cwnd = np.asarray(cwnd)

    quedas = []  # Reduções detectadas
    inicio = None  # Início da redução
    registrada = False  # Indica se a redução já foi registrada

    for k in range(1, len(cwnd)):

        if cwnd[k] > cwnd[k-1]:  # Janela voltou a crescer
            inicio = None
            registrada = False

        elif cwnd[k] < cwnd[k-1] and inicio is None:
            inicio = k  # Começou uma redução

        if inicio is not None and not registrada:

            # Verifica se a redução acumulada ultrapassou 20%
            if cwnd[k] < 0.8 * cwnd[inicio-1]:

                quedas.append(t[inicio])
                registrada = True

    return quedas

pasta_base = "dados/p4/reno-n2-B100"  # Pasta dos experimentos

resultados = []  # Guarda os resultados das três repetições

for rep in range(1, 4):  # Percorre as três repetições

    pasta = f"{pasta_base}/rep{rep}"  # Pasta da repetição atual

    flows, meta = load_run(pasta)  # Carrega os dados dos fluxos

    eventos = []  # Guarda as reduções desta repetição
    delta = 0.25  # Tolerância para agrupar as reduções

    for nome, df in flows.items():  # Percorre os fluxos

        t = df["t_s"]  # Tempos
        cwnd = df["cwnd_pkts"]  # Janelas
        ssthresh = df["ssthresh_pkts"]  # Limiares

        reducoes, timeouts = detect_backoffs(t, cwnd, ssthresh)

        for instante in reducoes:
            eventos.append((instante, nome))  # Guarda a redução

        quedas_graduais = detectar_quedas_graduais(t, cwnd)

        for instante in quedas_graduais:

            # Verifica se a redução ainda não foi detectada
            if not np.any(np.abs(reducoes - instante) <= delta):

                eventos.append((instante, nome))  # Guarda a nova redução

    eventos.sort()  # Ordena as reduções pelo tempo

    grupos = []  # Guarda os grupos desta repetição

    for instante, nome in eventos:

        if len(grupos) == 0:
            grupos.append([(instante, nome)])  # Cria o primeiro grupo

        else:
            inicio = grupos[-1][0][0]  # Início do último grupo

            if instante - inicio <= delta:
                grupos[-1].append((instante, nome))  # Mesmo grupo

            else:
                grupos.append([(instante, nome)])  # Novo grupo

    tempos, X, nomes = aligned(flows)  # Alinha as medições
    _, S, _ = aligned(flows, column="ssthresh_pkts")
    mu = [1, 1]  # Direção justa

    injusticas_picos = []  # Guarda a injustiça de cada pico

    fim_comum = min(df["t_s"].max() for df in flows.values())
    for indice, grupo in enumerate(grupos):  # Percorre os eventos de perda

        inicio = grupo[0][0]  # Instante da primeira redução

        t_antes = inicio - 0.01  # 10 ms antes da redução
        if inicio > fim_comum:
            continue  # Ignora o evento se algum fluxo já terminou

        i_antes = np.searchsorted(tempos, t_antes, side="right") - 1
        x_antes = X[i_antes]  # Janelas antes da perda
        s_antes = S[i_antes]  # Limiares dos dois fluxos

        # Ignora o evento se algum fluxo ainda não começou
        if np.any(np.isnan(x_antes)):
            continue

        # Ignora o evento se algum limiar ainda não foi registrado
        if np.any(np.isnan(s_antes)):
            continue

        # Ignora o evento se alguma janela estiver abaixo do ssthresh
        if np.any(x_antes < s_antes):
            continue
        
        U_pico = unfairness(x_antes, mu)  # Calcula a injustiça no pico

        w_media = np.mean(x_antes)  # Média das duas janelas

        piso_ruido = 1 / (2 * w_media)**2  # Piso de ruído

        diferenca = abs(x_antes[0] - x_antes[1])

        if U_pico <= piso_ruido or diferenca <= 1:
            break  # Encerra ao atingir o nível do ruído

        injusticas_picos.append((indice, U_pico))  # Guarda a injustiça

    razoes = []  # Guarda as razões desta repetição

    for i in range(1, len(injusticas_picos)):  # Percorre os picos

        indice_anterior, U_anterior = injusticas_picos[i-1]  # Pico anterior
        indice_novo, U_novo = injusticas_picos[i]  # Pico atual

        if indice_novo == indice_anterior + 1:  # Verifica se são consecutivos

            razao = U_novo / U_anterior  # Calcula a razão das injustiças
            grupo_anterior = grupos[indice_anterior]  # Grupo do pico anterior

            n_reduziram = len({nome for instante, nome in grupo_anterior})

            razoes.append((razao, n_reduziram))  # Guarda a razão e o número de fluxos

    resultados.append((rep, razoes))  # Guarda os resultados da repetição

# Exibição dos resultados
print("===== QUESTÃO 4.4 =====")

for rep, razoes in resultados:

    print("\n---------------------------------------------")
    print(f"Repetição {rep}")
    print("Quantidade de ciclos:", len(razoes))

    for i, (razao, n_reduziram) in enumerate(razoes, start=1):
        print(f"Ciclo {i}: {razao:.6f} | Fluxos que reduziram: {n_reduziram}")

medias = []  # Guarda a média de cada repetição

print("\n===== RAZÕES MÉDIAS =====")

for rep, razoes in resultados:

    sincronizadas = [razao for razao, n in razoes if n == 2]

    media = np.mean(sincronizadas)  # Média da repetição
    medias.append(media)

    print(f"Repetição {rep}: {media:.6f}")

media_geral = np.mean(medias)

print(f"Razão média geral: {media_geral:.6f}")
print("Previsão teórica: 0.25")

# Cálculo do intervalo de confiança de 95% da razão média

n = len(medias)  # Quantidade de repetições

desvio = np.std(medias, ddof=1)  # Desvio padrão amostral

erro_padrao = desvio / np.sqrt(n)

t_critico = 4.303  # Valor da distribuição t para 3 repetições

margem = t_critico * erro_padrao

limite_inferior = media_geral - margem
limite_superior = media_geral + margem

print(f"IC 95%: [{limite_inferior:.6f}, {limite_superior:.6f}]")