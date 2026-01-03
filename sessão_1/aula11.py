#  precedencia operadores
# 1. (m # m) (segundo + (primeiro))
# 2. **
# 3. * / // %
# 4. + -

conta_errada = 1 + 1 ** 5 + 5
print(conta_errada)

conta_certa = (1 + 1) ** (5 + 5)
print(conta_certa)