# Importa as funções que calculam U e I
from ig_metrics import unfairness, inefficiency

# Capacidade do gargalo
c = 10

# Direção justa: os dois fluxos têm o mesmo RTT
mu = [1, 1]

# Janelas dos dois fluxos antes da perda
x = [8, 2]

# Exibe as janelas dos fluxos
print("Caso 1: x =", x)

# Calcula e exibe a injustiça U
print("U =", unfairness(x, mu))

# Calcula e exibe a ineficiência I
print("I =", inefficiency(x, mu, c))

# Janelas dos dois fluxos após a redução pela metade
x = [4, 1]

# Exibe as novas janelas
print("Caso 2: x =", x)

# Calcula e exibe a nova injustiça U
print("U =", unfairness(x, mu))

# Calcula e exibe a nova ineficiência I
print("I =", inefficiency(x, mu, c))