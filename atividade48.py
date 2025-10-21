# Verificação de Senhas Fortes
# Permita que o usuário insira senhas até digitar uma com pelo menos 8 caracteres.
# Quando isso ocorrer, exiba “Senha válida, cadastro permitido.”
while True:
    senha = input("digite uma senha :")
    if len(senha) >= 8:
        print('senha valida,cadastro permitido.')
        break
    else:
        print("senha muito curta,tente novamente")
        