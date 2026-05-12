temperaturas = [
    [28, 31, 34, 33],
    [25, 27, 29, 28],
    [32, 35, 36, 34],
    [24, 26, 25, 27]
  ]

for i in range(len(temperaturas)):
  media_sala = sum(temperaturas[i]) / 4
  print(f"A média da sala {i+1} é: {media_sala}")

  registros_criticos = 0
  for j in range(len(temperaturas[i])):
    if temperaturas[i][j] >= 33:
      registros_criticos += 1
      maior_risco = f"sala {i+1}"
  print(f"{registros_criticos} registros críticos")
  print()

print("sala com maior risco é:", maior_risco)