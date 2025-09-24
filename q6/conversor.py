def conversor(valor, cotacao, tipo="real_para_dolar"):
    if tipo == "real_para_dolar":
        return valor / cotacao
    elif tipo == "dolar_para_real":
        return valor * cotacao
    else:
        raise ValueError("Tipo de conversão inválido.")