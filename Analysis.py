import random
import time
import statistics
import matplotlib.pyplot as plt

random.seed(42)

vetores = {
    1000: [random.randint(1, 100000) for _ in range(1000)],
    10000: [random.randint(1, 100000) for _ in range(10000)],
    100000: [random.randint(1, 100000) for _ in range(100000)]
}

# BUBBLE SORT

def bubble_sort(v):
    trocas = 0
    n = len(v)

    for i in range(n):
        houve_troca = False

        for j in range(n - i - 1):
            if v[j] > v[j + 1]:
                v[j], v[j + 1] = v[j + 1], v[j]
                trocas += 1
                houve_troca = True

        if not houve_troca:
            break

    return trocas

# MERGE SORT

def merge_sort(v):

    movimentacoes = [0]

    def merge(esq, dir):

        resultado = []

        i = 0
        j = 0

        while i < len(esq) and j < len(dir):

            if esq[i] <= dir[j]:
                resultado.append(esq[i])
                i += 1
            else:
                resultado.append(dir[j])
                j += 1

            movimentacoes[0] += 1

        while i < len(esq):
            resultado.append(esq[i])
            i += 1
            movimentacoes[0] += 1

        while j < len(dir):
            resultado.append(dir[j])
            j += 1
            movimentacoes[0] += 1

        return resultado

    def sort(lista):

        if len(lista) <= 1:
            return lista

        meio = len(lista) // 2

        esquerda = sort(lista[:meio])
        direita = sort(lista[meio:])

        return merge(esquerda, direita)

    sort(v)

    return movimentacoes[0]

# HEAP SORT

def heapify(v, n, i, trocas):

    maior = i

    esq = 2 * i + 1
    dir = 2 * i + 2

    if esq < n and v[esq] > v[maior]:
        maior = esq

    if dir < n and v[dir] > v[maior]:
        maior = dir

    if maior != i:

        v[i], v[maior] = v[maior], v[i]

        trocas[0] += 1

        heapify(v, n, maior, trocas)

def heap_sort(v):

    trocas = [0]

    n = len(v)

    for i in range(n // 2 - 1, -1, -1):
        heapify(v, n, i, trocas)

    for i in range(n - 1, 0, -1):

        v[0], v[i] = v[i], v[0]

        trocas[0] += 1

        heapify(v, i, 0, trocas)

    return trocas[0]

# TESTES

resultados = {}

algoritmos = {
    "Bubble Sort": bubble_sort,
    "Merge Sort": merge_sort,
    "Heap Sort": heap_sort
}

for tamanho, vetor_original in vetores.items():

    resultados[tamanho] = {}

    print(f"\n{'='*60}")
    print(f"VETOR COM {tamanho} ELEMENTOS")
    print(f"{'='*60}")

    for nome, algoritmo in algoritmos.items():

        tempos = []
        operacoes = []

        print(f"\nExecutando {nome}...")

        for execucao in range(3):

            vetor = vetor_original.copy()

            inicio = time.perf_counter()

            qtd = algoritmo(vetor)

            fim = time.perf_counter()

            tempo = fim - inicio

            tempos.append(tempo)
            operacoes.append(qtd)

            print(
                f"Execução {execucao + 1}: "
                f"{tempo:.6f} s"
            )

        media = statistics.mean(tempos)

        desvio = (
            statistics.stdev(tempos)
            if len(tempos) > 1
            else 0
        )

        resultados[tamanho][nome] = {
            "tempos": tempos,
            "media": media,
            "desvio": desvio,
            "operacoes": operacoes[0]
        }

        print(f"Média: {media:.6f} s")
        print(f"Desvio padrão: {desvio:.6f}")
        print(f"Trocas/Movimentações: {operacoes[0]}")

# RESUMO

print("\n\nRESUMO FINAL")

for tamanho in resultados:

    print(f"\nTamanho = {tamanho}")

    for algoritmo in resultados[tamanho]:

        dados = resultados[tamanho][algoritmo]

        print(
            f"{algoritmo:15}"
            f" Média={dados['media']:.6f}s"
            f" Desvio={dados['desvio']:.6f}"
            f" Operações={dados['operacoes']}"
        )

# GRAFICO

tamanhos = [1000, 10000, 100000]

bubble_medias = [
    resultados[t]["Bubble Sort"]["media"]
    for t in tamanhos
]

merge_medias = [
    resultados[t]["Merge Sort"]["media"]
    for t in tamanhos
]

heap_medias = [
    resultados[t]["Heap Sort"]["media"]
    for t in tamanhos
]

plt.figure(figsize=(8, 5))

plt.plot(
    tamanhos,
    bubble_medias,
    marker="o",
    label="Bubble Sort"
)

plt.plot(
    tamanhos,
    merge_medias,
    marker="o",
    label="Merge Sort"
)

plt.plot(
    tamanhos,
    heap_medias,
    marker="o",
    label="Heap Sort"
)

plt.xlabel("Tamanho do vetor")
plt.ylabel("Tempo médio (s)")
plt.title("Comparação dos Algoritmos de Ordenação")

plt.xscale("log")
plt.yscale("log")

plt.grid(True)
plt.legend()

plt.show()