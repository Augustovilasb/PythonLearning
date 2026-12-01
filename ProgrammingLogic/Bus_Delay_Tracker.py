delays = []
delay = 0

print("")
print("*"*5,"DELAY TRACKER","*"*5)
print("1. Add a delay")
print("2. Remove a delay")
print("3. Show all delays")
print("4. Show statistics")
print("5. Exit")
print("*"*25)

user_choose = input("Pick an option: ")

#WHILE MENU
while not user_choose == "5":

    if user_choose == "1":
        print("")
        print("Adding a delay...")
        bus = input("Enter the bus number(name): ")
        delay = input("Enter the delay in minutes (0-120): ")

        while not delay.isdigit() or int(delay) < 0 or int(delay) > 120:
            delay = input("Invalid input, please, enter the delay in minutes (0-120): ")

        delay = int(delay)
        delays.append([bus, delay])

    elif user_choose == "2":
        print("1. Last delay?")
        print("2. Specific delay?")
        print("3. All delays?")
        print("4. Return")
        remove = input("Choose which one would u like to remove: ")

        while not remove == "4":

            if remove == "1":
                print(delays)
                print("Removing the last delay only...")
                delays.pop()
                print(delays)

            elif remove == "2":
                print(delays)
                specific_delay = int(input("Which one would u like to remove?"))
                print(f"Removing the delay {specific_delay}...")
                delays.remove(delays[specific_delay - 1])

            elif remove == "3":
                print(delays)
                print("Removing...")
                delays.clear()
                print("Empty list...")
                print(delays)

            remove = input("Choose which one would u like to remove: ")

    elif user_choose == "3":
        print("Showing the delays...")

        print("")
        print(f"{'Bus':<12}{'Delay':<6}")
        print("-"*30)

        for row in delays:
            print(f"{row[0]:<12}{row[1]:<6}")
        print("")

    elif user_choose == "4":

        if len(delays) == 0:
            print("No delays recorded.")

        else:
            minutes = []
            total = 0
            above = 0

            for row in delays:
                minutes.append(row[1])
                total += row[1]

            avg = total / len(minutes)

            for minute in minutes:
                if minute > avg:
                    above += 1

            print("")
            print(f"Average delay: {avg:.2f} min")
            print(f"Longest delay: {max(minutes)} min")
            print(f"Shortest delay: {min(minutes)} min")
            print(f"Above average: {above}")
            print("")

    else:
        print("Invalid option.")

    user_choose = input("Please, pick an option between 1 and 5: ")

print("Goodbye!")





# lista 2D que vai guardar cada atraso como [ônibus, minutos]
delays = []

# variável do atraso (vai ser preenchida pelo input)
delay = 0

# mostra o menu uma vez, antes do loop
print("")
print("*"*5,"DELAY TRACKER","*"*5)
print("1. Add a delay")
print("2. Remove a delay")
print("3. Show all delays")
print("4. Show statistics")
print("5. Exit")
print("*"*25)

# lê a primeira opção ANTES do loop
# fica como TEXTO, por isso os ifs comparam com "1", "2"... entre aspas
user_choose = input("Pick an option: ")

# LOOP DO MENU: repete enquanto o usuário não escolher 5 (sair)
while not user_choose == "5":

    # ---------- OPÇÃO 1: adicionar um atraso ----------
    if user_choose == "1":
        print("")
        print("Adding a delay...")

        # lê o nome/número do ônibus
        bus = input("Enter the bus number(name): ")

        # lê o atraso como TEXTO (pra não quebrar se digitar letra)
        delay = input("Enter the delay in minutes (0-120): ")

        # pede de novo se não for número OU se for menor que 0 OU maior que 120
        while not delay.isdigit() or int(delay) < 0 or int(delay) > 120:
            delay = input("Invalid input, please, enter the delay in minutes (0-120): ")

        # só agora converte pra número, porque já sabemos que é válido
        delay = int(delay)

        # guarda o ônibus e o atraso juntos, como uma linha nova da lista 2D
        # os [ ] juntam os dois numa lista só, porque o append aceita 1 coisa
        delays.append([bus, delay])

    # ---------- OPÇÃO 2: remover (com submenu) ----------
    elif user_choose == "2":

        # mostra o submenu
        print("1. Last delay?")
        print("2. Specific delay?")
        print("3. All delays?")
        print("4. Return")

        # lê a opção do submenu antes do loop dele
        remove = input("Choose which one would u like to remove: ")

        # LOOP DO SUBMENU: repete até escolher 4 (voltar pro menu principal)
        while not remove == "4":

            # remove o ÚLTIMO atraso da lista
            if remove == "1":
                print(delays)
                print("Removing the last delay only...")
                delays.pop()
                print(delays)

            # remove um atraso ESPECÍFICO, pela posição
            elif remove == "2":
                print(delays)

                # int() porque a posição tem que ser número
                specific_delay = int(input("Which one would u like to remove?"))
                print(f"Removing the delay {specific_delay}...")

                # -1 porque o usuário conta do 1, mas a lista começa no 0
                delays.remove(delays[specific_delay - 1])

            # remove TODOS os atrasos
            elif remove == "3":
                print(delays)
                print("Removing...")

                # clear() esvazia a lista inteira
                delays.clear()
                print("Empty list...")
                print(delays)

            # lê de novo na ÚLTIMA linha do submenu, senão ele nunca termina
            remove = input("Choose which one would u like to remove: ")

    # ---------- OPÇÃO 3: mostrar todos em tabela ----------
    elif user_choose == "3":
        print("Showing the delays...")

        # cabeçalho fora do for, pra aparecer só uma vez
        print("")
        print(f"{'Bus':<12}{'Delay':<6}")
        print("-"*30)

        # o for pega uma linha de cada vez, tipo ["46A", 12]
        # row[0] é o ônibus e row[1] é o atraso
        for row in delays:
            print(f"{row[0]:<12}{row[1]:<6}")
        print("")

    # ---------- OPÇÃO 4: estatísticas ----------
    elif user_choose == "4":

        # se a lista estiver vazia, não tem o que calcular
        # (sem isso, dividir por zero quebraria o programa)
        if len(delays) == 0:
            print("No delays recorded.")

        else:
            # lista só com os minutos, pra usar max e min
            minutes = []

            # acumulador da soma, começa em zero
            total = 0

            # contador de atrasos acima da média
            above = 0

            # passa por cada linha: guarda os minutos e soma no total
            for row in delays:
                minutes.append(row[1])
                total += row[1]

            # média = total dividido pela quantidade de atrasos
            # calculada DEPOIS do for, quando o total já está completo
            avg = total / len(minutes)

            # passa por cada atraso e conta quem está acima da média
            for minute in minutes:
                if minute > avg:
                    above += 1

            # mostra os resultados
            print("")
            print(f"Average delay: {avg:.2f} min")          # média com 2 casas
            print(f"Longest delay: {max(minutes)} min")     # maior atraso
            print(f"Shortest delay: {min(minutes)} min")    # menor atraso
            print(f"Above average: {above}")               # quantos acima da média
            print("")

    # ---------- QUALQUER OUTRA OPÇÃO ----------
    else:
        print("Invalid option.")

    # lê a próxima opção na ÚLTIMA linha do loop (padrão do menu)
    user_choose = input("Please, pick an option between 1 and 5: ")

# roda só quando o loop termina, ou seja, quando o usuário escolhe 5
print("Goodbye!")