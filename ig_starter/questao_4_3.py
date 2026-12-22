from ig_metrics import load_run, detect_backoffs, aligned, unfairness
import numpy as np

# Localização dos dados experimentais
pasta = "dados/p4/reno-n2-B100/rep1"

# Carregar os dados
flows, meta = load_run(pasta)

eventos = []  # Reduções dos dois fluxos
grupos = []  # Grupos de reduções
rtts = []  # RTTs médios
resultados_fluxos = []  # Resultados individuais
resultados_eventos = []  # Resultados dos eventos

delta = 0.25  # Tolerância temporal em segundos


# ==================================================
# 1. DETECTAR AS REDUÇÕES
# ==================================================

for nome, df in flows.items():

    t = df["t_s"]
    cwnd = df["cwnd_pkts"]
    ssthresh = df["ssthresh_pkts"]

    reducoes, timeouts = detect_backoffs(t, cwnd, ssthresh)

    for instante in reducoes:
        eventos.append((instante, nome))

    # Calcular o RTT médio do fluxo
    rtt = df["srtt_ms"].mean()
    rtts.append(rtt)

    # Guardar os resultados individuais
    resultados_fluxos.append((nome, reducoes, timeouts, rtt))


# ==================================================
# 2. AGRUPAR AS REDUÇÕES
# ==================================================

eventos.sort()

for instante, nome in eventos:

    if len(grupos) == 0:
        grupos.append([(instante, nome)])

    else:
        inicio = grupos[-1][0][0]

        if instante - inicio <= delta:
            grupos[-1].append((instante, nome))
        else:
            grupos.append([(instante, nome)])


# ==================================================
# 3. CALCULAR O RTT MÉDIO
# ==================================================

RTT = np.mean(rtts) / 1000


# ==================================================
# 4. CALCULAR A INJUSTIÇA ANTES E DEPOIS
# ==================================================

tempos, X, nomes = aligned(flows)
mu = [1, 1]

fim_comum = min(df["t_s"].max() for df in flows.values())

for grupo in grupos:

    inicio = grupo[0][0]
    fim = grupo[-1][0]

    t_antes = inicio - 0.01
    t_depois = fim + RTT

    # Ignorar eventos após o término de um fluxo
    if t_depois > fim_comum:
        continue

    # Encontrar os índices das medições
    i_antes = np.searchsorted(tempos, t_antes, side="right") - 1
    i_depois = np.searchsorted(tempos, t_depois, side="right") - 1

    # Ignorar instantes anteriores à grade temporal
    if i_antes < 0 or i_depois < 0:
        continue

    # Recuperar as janelas
    x_antes = X[i_antes]
    x_depois = X[i_depois]

    # Ignorar medições inválidas
    if np.any(np.isnan(x_antes)) or np.any(np.isnan(x_depois)):
        continue

    # Calcular a injustiça
    U_antes = unfairness(x_antes, mu)
    U_depois = unfairness(x_depois, mu)

    # Contar os fluxos atingidos
    n_reduziram = len({nome for instante, nome in grupo})

    # Calcular a fração restante das janelas
    fatores = x_depois / x_antes

    # Guardar os resultados do evento
    resultados_eventos.append({
        "inicio": inicio,
        "n_reduziram": n_reduziram,
        "x_antes": x_antes,
        "x_depois": x_depois,
        "U_antes": U_antes,
        "U_depois": U_depois,
        "fatores": fatores
    })


# ==================================================
# 5. EXIBIR TODOS OS RESULTADOS
# ==================================================

print("\n===== REDUÇÕES DETECTADAS =====")

for nome, reducoes, timeouts, rtt in resultados_fluxos:
    print(f"\nFluxo: {nome}")
    print("Reduções:", reducoes)
    print("Quantidade de reduções:", len(reducoes))
    print("Possíveis timeouts:", timeouts)


print("\n===== GRUPOS DE REDUÇÕES =====")

for grupo in grupos:
    print(grupo)

print("\nTotal de grupos:", len(grupos))


print("\n===== RTT MÉDIO =====")

for nome, reducoes, timeouts, rtt in resultados_fluxos:
    print(f"{nome}: {rtt:.2f} ms")

print(f"RTT médio dos fluxos: {RTT:.6f} s")


print("\n===== ANÁLISE DA INJUSTIÇA =====")

for resultado in resultados_eventos:

    print("\n" + "-" * 45)
    print(f"Evento em {resultado['inicio']:.4f} s")
    print("Fluxos que reduziram:", resultado["n_reduziram"])
    print("Janelas antes: ", resultado["x_antes"])
    print("Janelas depois:", resultado["x_depois"])
    print(f"Injustiça antes:  {resultado['U_antes']:.6f}")
    print(f"Injustiça depois: {resultado['U_depois']:.6f}")
    print(f"Fatores de redução: {resultado['fatores'][0]:.4f} e "
          f"{resultado['fatores'][1]:.4f}")


print("\n===== RESUMO =====")
print("Total de eventos detectados:", len(grupos))
print("Total de eventos analisados:", len(resultados_eventos))