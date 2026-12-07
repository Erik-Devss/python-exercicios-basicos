def senha_forte(senha):
    if len(senha) < 8:
        return "fraca"

    tem_maiuscula = False
    tem_minuscula = False
    tem_numero = False

    for caractere in senha:
        if caractere >= "A" and caractere <= "Z":
            tem_maiuscula = True
        elif caractere >= "a" and caractere <= "z":
            tem_minuscula = True
        elif caractere >= "0" and caractere <= "9":
            tem_numero = True

    if tem_maiuscula and tem_minuscula and tem_numero:
        return "forte"
    else:
        return "fraca"

senha = input("Digite uma senha: ")
print("A senha é", senha_forte(senha))