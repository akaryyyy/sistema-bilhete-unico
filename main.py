from funcoes import (
    cadastro_usuario,
    menu_opcoes,
    recarregar,
    passar_catraca,
    ver_saldo,
    mostrar_extrato
)


def main():

    print("\n" + "🚌" * 20)
    print("BEM-VINDO AO BILHETE ÚNICO DA TRANSPARATY".center(40))
    print("🚌" * 20)
    
    # cadaastro do bilhete usuario
    bilhete = cadastro_usuario()
    
    # validação se cpf foi aceito
    if bilhete == "cpf-invalido":
        print("⚠️ Sistema foi encerrado por CPF inválido. Tente outra vez")
        return
    
    # loop do mennu
    while True:
        opcao = menu_opcoes()
        
        match opcao:
            case "1":
                recarregar(bilhete)
            case "2":
                passar_catraca(bilhete)
            case "3":
                ver_saldo(bilhete)
            case "4":
                mostrar_extrato(bilhete)
            case "5":
                print("\n👋 Obrigado por usar o Bilhete Único da Transparaty! Até logo!")
                print("=" * 40)
                break
            case _:
                print("❌ Opção inválida! Digite um número de 1 a 5.")

# explicação do if __name__ == "__main__":
# esse codigo garante que a função main() seja executada apenas quando este arquivo for executado
# diretamente, e não quando for importado como módulo em outro arquivo.
if __name__ == "__main__":
    main()