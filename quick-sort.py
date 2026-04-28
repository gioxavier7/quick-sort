def quick_sort(vetor, inicio, fim):
    # Verifica se ainda existe mais de um elemento para ordenar
    if inicio < fim:
        # Encontra a posição correta do pivô
        posicao_pivo = particionar(vetor, inicio, fim)

        # Ordena os elementos à esquerda do pivô
        quick_sort(vetor, inicio, posicao_pivo - 1)

        # Ordena os elementos à direita do pivô
        quick_sort(vetor, posicao_pivo + 1, fim)


def particionar(vetor, inicio, fim):
    # Escolhe o último elemento como pivô
    pivo = vetor[fim]

    # i indica a posição onde os menores elementos serão colocados
    i = inicio - 1

    # Percorre o vetor comparando cada elemento com o pivô
    for j in range(inicio, fim):

        # Se o elemento atual for menor ou igual ao pivô
        if vetor[j] <= pivo:
            # Avança a posição dos menores
            i += 1

            # Troca os elementos de lugar
            vetor[i], vetor[j] = vetor[j], vetor[i]

    # Coloca o pivô em sua posição definitiva
    vetor[i + 1], vetor[fim] = vetor[fim], vetor[i + 1]

    # Retorna a posição final do pivô
    return i + 1

# Rodando função
vetor = [8, 3, 1, 7, 0, 10, 2]

quick_sort(vetor, 0, len(vetor) - 1)

print("Vetor ordenado:", vetor)