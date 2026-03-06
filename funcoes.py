def validar_valor(valor):
    # validação do valor da recarga
    try:
        valor_num = float(valor)
        return valor_num > 0
    except ValueError:
        return False


def cadastro_usuario():
    # cadastro do usuário
    print("\n" + "=" * 40)
    print("CADASTRO DE NOVO BILHETE DA TRANSPARATY 🚌")
    print("=" * 40)
    
    nome = input("Digite seu nome: ").strip()
    cpf = input("Digite seu CPF (digitar apenas números): ").strip()
    
    # validação do cpf
    if len(cpf) != 11 or not cpf.isdigit():
        print("❌ CPF inválido! Deve conter 11 dígitos numéricos.")
        return "cpf-invalido"
    
    # dicionario do bilhete
    bilhete = {
        "nome": nome,
        "cpf": cpf,
        "saldo": 0.0,
        "extrato": []
    }
    
    print(f"✅ Bilhete criado com sucesso para {nome}!")
    return bilhete


def menu_opcoes():
    
    # * 40 - é uma forma de criar uma linha de separação visual usando o caractere "=" repetido 40 vezes
    print("\n" + "=" * 40)
    print("BILHETE ÚNICO - MENU PRINCIPAL DA TRANSPARATY 🚌")
    print("=" * 40)
    print("1 - Recarregar bilhete")
    print("2 - Passar na catraca")
    print("3 - Ver saldo")
    print("4 - Ver extrato")
    print("5 - Encerrar sistema")
    print("=" * 40)
    
    opcao = input("Digite um numero correspondente as opções: ").strip()
    return opcao


def recarregar(bilhete):
    
    print("\n💰 RECARGA DE BILHETE")
    
    while True:
        valor_recarga = input("Digite o valor da recarga (R$): ")
        
        if not validar_valor(valor_recarga):
            print("❌ Valor inválido! Digite um valor positivo.")
            continue
        
        valor = float(valor_recarga)
        break
    
    bilhete["saldo"] += valor
    registro = f"Recarga: +R$ {valor:.2f}"
    bilhete["extrato"].append(registro)
    
    print(f"✅ Recarga realizada! Novo saldo: R$ {bilhete['saldo']:.2f}")


def passar_catraca(bilhete):
    
    tarifa = 4.40
    
    if bilhete['saldo'] >= tarifa:
        bilhete['saldo'] -= tarifa
        registro = f"Passagem: -R$ {tarifa:.2f}"
        bilhete['extrato'].append(registro)
        print(f"✅ Passagem liberada! Saldo: R$ {bilhete['saldo']:.2f}")
    else:
        registro = "Tentativa sem saldo"
        bilhete['extrato'].append(registro)
        print(f"❌ Saldo insuficiente! Saldo atual: R$ {bilhete['saldo']:.2f}")
        return


def ver_saldo(bilhete):
    
    print(f"\n💵 SALDO ATUAL: R$ {bilhete['saldo']:.2f}")

   # o método .2f é usado para formatar o número como um valor monetário, garantindo que ele seja exibido com duas casas decimais, 
   # mesmo que o valor seja um número inteiro. Por exemplo, se o saldo for 10, ele será exibido como R$ 10.00, mantendo a consistência visual do formato monetário. 


def mostrar_extrato(bilhete):
    
    
    print("\n" + "=" * 40)
    print("EXTRATO DO BILHETE")
    print("=" * 40)
    
    if not bilhete["extrato"]:
        print("Sem movimentações.")
    else:
        for i, movimentacao in enumerate(bilhete['extrato'], 1):
            print(f"{i}. {movimentacao}")
    
    print("=" * 40)

  # enumerate é uma função que permite iterar sobre uma lista e obter tanto o índice quanto o valor de cada elemento. No caso do extrato, 
  # ele exibe o número da movimentação seguido da descrição da mesma. Segundo o que pesquisei! 
