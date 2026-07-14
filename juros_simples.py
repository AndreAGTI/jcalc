# -- JCALC - Calculadora de Juros Simples -- #
# By AGTI

# O objetivo do programa é calcular os juros totais e o valor final de um empréstimo.
# Ele exibirá também o valor dos juros mês a mês.

# Etapa 1 - Declarando as variáveis...
print("BEM-VINDO(A) A CALCULADORA DE JUROS SIMPLES 📲😁 ")

valor_do_empréstimo = float(input("Por favor, digite o valor do empréstimo: "))
valor_da_taxa = float(input("Agora, o valor da taxa (Mensal/Anual): "))
valor_do_tempo = int(input("Por fim, digite a quantidade de tempo (Mensal) "))
mês = 1

valor_mês = 0

# Etapa 2 - Verificando as condições...

# Irá repitar até que o mês seja menor do que o tempo informado.

while mês <= valor_do_tempo:
    # Verificar se o tempo informado é maior do que 1 ano (12 meses).
    if valor_do_tempo >= 12:
        # Cálculo do juros simples.
        juros_simples = valor_do_empréstimo * valor_da_taxa / 100 * 12   
        montante = valor_do_empréstimo + (juros_simples * valor_do_tempo / 12)
        # Calcular o valor do juros por mês.
        valor_mês = valor_mês + juros_simples / 12  
        
        print("------------------------------------------")
        print(f"O Valor do mês {mês} é: R${valor_mês:5.2f}")
        print("------------------------------------------") 
    else:
        # Este é o caso que o tempo é menor do que 12 meses.
        juros_simples = valor_do_empréstimo * valor_da_taxa / 100 
        montante = valor_do_empréstimo + (juros_simples * valor_do_tempo)
        valor_mês = valor_mês + juros_simples
        
        print("------------------------------------------")
        print(f"O Valor do mês {mês} é: R${valor_mês:5.2f}")
        print("------------------------------------------") 

    mês = mês + 1

# Etapa 3 - Exibindo os resultados...
print("------------------------------------------")
print(f"O Valor total do juros é: R${valor_mês:5.2f}")
print("------------------------------------------")
print(f"O Montante final é: R${montante:5.2f} ")
print("------------------------------------------")       