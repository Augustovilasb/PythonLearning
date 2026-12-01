value = float(input("Enter the value: "))

values = []
total = 0
avg = 0
Higher = 0
lowest = value

while value != 0:
    values.append(value)
    total +=value
    avg = total / len(values)

    if Higher < value:
        Higher = value

    if lowest > value:
        lowest = value

    value = float(input("Enter the value: "))

print("")
print(f"Tips: {len(values)}")
print(f"Total: {total:.2f}")
print(f"Avg: {avg:.2f}")
print(f"Higher: {Higher:.2f}")
print(f"lowest: {lowest:.2f}")
print(f"Values: {values}")






# # lê a primeira gorjeta ANTES do loop (padrão sentinela)
# value = float(input("Enter the value: "))
#
# # lista que vai guardar todas as gorjetas
# values = []
#
# # acumulador da soma, começa em zero
# total = 0
#
# # média, calculada dentro do loop
# avg = 0
#
# # maior gorjeta até agora
# Higher = 0
#
# # menor gorjeta até agora, começa com a primeira gorjeta digitada
# # (se começasse em 0, nenhuma gorjeta seria menor que ele)
# lowest = value
#
# # repete enquanto o usuário não digitar 0 (o 0 é o valor de parada)
# while value != 0:
#
#     # guarda a gorjeta na lista
#     values.append(value)
#
#     # soma a gorjeta no total
#     total += value
#
#     # média = total dividido pela quantidade de gorjetas na lista
#     avg = total / len(values)
#
#     # se essa gorjeta for maior que a maior anotada, ela vira a nova maior
#     if Higher < value:
#         Higher = value
#
#     # se essa gorjeta for menor que a menor anotada, ela vira a nova menor
#     if lowest > value:
#         lowest = value
#
#     # lê a próxima gorjeta na ÚLTIMA linha do loop
#     # assim o while confere o valor antes de ele entrar na lista (o 0 nunca entra)
#     value = float(input("Enter the value: "))
#
# # mostra os resultados depois que o loop termina
# print("")
# print(f"Tips: {len(values)}")         # quantidade de gorjetas
# print(f"Total: {total:.2f}")          # soma, com 2 casas decimais
# print(f"Avg: {avg:.2f}")              # média, com 2 casas decimais
# print(f"Higher: {Higher:.2f}")        # maior gorjeta
# print(f"lowest: {lowest:.2f}")        # menor gorjeta
# print(f"Values: {values}")            # lista com todas as gorjetas