# Gerenciador de Despesas Pessoais 

import json
import os

# Caminho do meu arquivo:
caminho_arquivo = "Gerenciador_Despesas"
nome_arquivo = "despesas.json"
ARQUIVO = os.path.join(caminho_arquivo,nome_arquivo)

# Criando função para carregar o arquivo:
def carregar_dados():
    if os.path.exists(ARQUIVO):
        with open (ARQUIVO,"r") as arquivo:
            return json.load(arquivo)
    else:
        return []
    
#Criando função para adicionar dados no arquivo:
def salvar_dados(dados):
    with open (ARQUIVO,"w") as arquivo:
        json.dump(dados,arquivo,indent=4)

#Adicionar uma transação:
def adicionar_transacao(tipo,descricao,valor):
    dados_transacao = carregar_dados()
    transacao = {
        "tipo": tipo, #Adiciona uma receita ou uma despesa
        "descricao":descricao,
        "valor": valor
    }
    dados_transacao.append(transacao)
    salvar_dados(dados_transacao)

    print (f"{tipo} adicionado com sucesso!")

#Listar as transações realizadas:
def listar_transacoes():
    dados_list = carregar_dados()
    if not dados_list:
        print ("Nenhuma transação registrada até o momento")
        return

    print ("\n Lista de Transações:")
    for i, t in enumerate (dados_list, start=1):
        print (f"{i}. {t["tipo"]} - {t["descricao"]}: R${t["valor"]:.2f}")

# Função para mostrar saldo atual
def mostrar_saldo():
    dados = carregar_dados()
    saldo = 0
    for t in dados:
        if t["tipo"] == "receita":
            saldo += t["valor"]
        else:
            saldo -= t["valor"]

    print(f"\n Saldo atual: R$ {saldo:.2f}")

# Função principal (menu)
def menu():
    while True:
        print("\n=== Gerenciador de Despesas ===")
        print("1. Adicionar Receita")
        print("2. Adicionar Despesa")
        print("3. Listar Transações")
        print("4. Mostrar Saldo")
        print("5. Sair")

        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            descricao = input("Descrição da receita: ")
            valor = float(input("Valor da receita: "))
            adicionar_transacao("receita", descricao, valor)

        elif escolha == "2":
            descricao = input("Descrição da despesa: ")
            valor = float(input("Valor da despesa: "))
            adicionar_transacao("despesa", descricao, valor)

        elif escolha == "3":
            listar_transacoes()

        elif escolha == "4":
            mostrar_saldo()

        elif escolha == "5":
            print("👋 Saindo do programa...")
            break

        else:
            print("Opção inválida! Tente novamente.")

# Executa o programa
if __name__ == "__main__":
    menu()

