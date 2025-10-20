sequencia1 = [4,3,25,8,19,6,25,8,16,35,45,22,8,3,16,25,7]
sequencia2 = [4,5,7,9,46,45,14,4,64,7,65,2,1,6,8,45,14,11]
sequencia3 = [4,6,7,8,1,6,10,15,16,4,2,1,4,6,12,15,16,11]
tamanho_quadro = 8

def fifo(sequencia):
    quadro = [0] * tamanho_quadro
    i = 0
    falta_de_pagina = 0
    acertos = 0
    
    for numero in sequencia:    
        if numero not in quadro:
            valor_antigo = quadro[i]
            quadro[i] = numero
            resultado = f"Falta de página (Saiu: {valor_antigo}, Entrou: {numero})"
            i = (i + 1) % tamanho_quadro
            falta_de_pagina += 1
        else:
            acertos += 1
            resultado = f"Acerto (Página: {numero})"
        print(f"{quadro} -> {resultado}")
    print(f"Estado Final FIFO: {quadro}\n")
    print(f"Total de faltas de pagina: {falta_de_pagina}\n")
    print(f"Total de acertos: {acertos}\n")

    
def lru(sequencia):
    quadro = [0] * tamanho_quadro
    ordem_de_uso = []
    i = 0
    falta_de_pagina = 0
    acertos = 0
    
    for numero in sequencia:
        if numero in quadro:
            resultado = f"Acerto (Página: {numero})"
            ordem_de_uso.remove(numero)
            ordem_de_uso.append(numero)
            acertos += 1
        else:
            if len(ordem_de_uso) < tamanho_quadro:
                valor_antigo = quadro[i]
                quadro[i] = numero
                resultado = f"Falta de página (Saiu: {valor_antigo}, Entrou: {numero})"
                falta_de_pagina += 1
                ordem_de_uso.append(numero)
                i += 1
            else:
                vitima = ordem_de_uso.pop(0)
                indice_para_troca = quadro.index(vitima)
                quadro[indice_para_troca] = numero
                resultado = f"Falta de página (Saiu: {vitima}, Entrou: {numero})"
                falta_de_pagina += 1
                ordem_de_uso.append(numero)
        print(f"{quadro} -> {resultado}")
    print(f"Estado Final LRU: {quadro}\n")
    print(f"Total de faltas de pagina: {falta_de_pagina}\n")
    print(f"Total de acertos: {acertos}\n")


def mru(sequencia):
    quadro = [0] * tamanho_quadro
    ordem_de_uso = []
    i = 0
    falta_de_pagina = 0
    acertos = 0

    for numero in sequencia:
        if numero in quadro:
            resultado = f"Acerto (Página: {numero})"
            ordem_de_uso.remove(numero)
            ordem_de_uso.append(numero)
            acertos += 1
        else:
            if len(ordem_de_uso) < tamanho_quadro:
                valor_antigo = quadro[i]
                quadro[i] = numero
                resultado = f"Falta de página (Saiu: {valor_antigo}, Entrou: {numero})"
                falta_de_pagina += 1
                ordem_de_uso.append(numero)
                i += 1
            else:
                vitima = ordem_de_uso.pop() 
                indice_para_troca = quadro.index(vitima)
                quadro[indice_para_troca] = numero
                resultado = f"Falta de página (Saiu: {vitima}, Entrou: {numero})"
                falta_de_pagina += 1
                ordem_de_uso.append(numero)
        print(f"{quadro} -> {resultado}")
    print(f"Estado Final MRU: {quadro}\n")
    print(f"Total de faltas de pagina: {falta_de_pagina}\n")
    print(f"Total de acertos: {acertos}\n")


## Qual o quadro da página 7 na primeira sequencia
## Qual o quadro na pagina 11 para a sequencia 2 e 3


if __name__ == "__main__":
    print("="*50)
    print("### ALGORITMO FIFO - SEQUÊNCIA 1 ###")
    fifo(sequencia1)
    
    print("="*50)
    print("### ALGORITMO FIFO - SEQUÊNCIA 2 ###")
    fifo(sequencia2)
    
    print("="*50)
    print("### ALGORITMO FIFO - SEQUÊNCIA 3 ###")
    fifo(sequencia3)

    print("="*50)
    print("### ALGORITMO LRU - SEQUÊNCIA 1 ###")
    lru(sequencia1)

    print("="*50)
    print("### ALGORITMO LRU - SEQUÊNCIA 2 ###")
    lru(sequencia2)

    print("="*50)
    print("### ALGORITMO LRU - SEQUÊNCIA 3 ###")
    lru(sequencia3)

    print("="*50)
    print("### ALGORITMO MRU - SEQUÊNCIA 1 ###")
    mru(sequencia1)

    print("="*50)
    print("### ALGORITMO MRU - SEQUÊNCIA 2 ###")
    mru(sequencia2)
    
    print("="*50)
    print("### ALGORITMO MRU - SEQUÊNCIA 3 ###")
    mru(sequencia3)