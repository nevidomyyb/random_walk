# Random Walk — A Aposta da Escada

## O Cenário

Imagine que você aposta com um amigo que consegue chegar ao **degrau 60** de uma escada partindo do degrau 0. A cada turno, você joga um dado de 6 faces e as regras são:

| Dado | O que acontece |
|------|----------------|
| 1 ou 2 | Desce 1 degrau (mínimo: degrau 0) |
| 3, 4 ou 5 | Sobe 1 degrau |
| 6 | Joga o dado de novo e sobe esse número de degraus |

Além disso, a cada movimento existe uma chance de **0,1%** de você tropeçar e voltar ao degrau 0.

**Pergunta:** qual é a chance de você ganhar a aposta?

---

## Duas formas de responder

### 1. Cálculo analítico
Montar equações de probabilidade que descrevem exatamente o processo. Funciona, mas pode ser bem complexo para regras assimétricas como essa.

### 2. Hacker Statistics (simulação)
Simular o jogo milhares de vezes no computador e contar em quantas delas você chegou ao degrau 60. Se em 10.000 simulações você chegou em 7.800 delas, a probabilidade estimada é **78%**.

Essa segunda abordagem é chamada de **hacker statistics**: em vez de resolver matematicamente, você deixa o computador "jogar" o jogo muitas vezes e observa o resultado.

---

## O que o código faz

```
jogar_100_vezes()   →  simula uma única caminhada (100 lançamentos de dado)
jogar_n_vezes(n)    →  repete a simulação n vezes e coleta os resultados finais
criar_grafico()     →  plota a evolução e a distribuição dos resultados
```

O gráfico gerado tem dois painéis:

- **Painel superior:** mostra o caminho percorrido em cada simulação. Cada linha é uma caminhada diferente — repare como nenhuma delas é igual, o que ilustra a aleatoriedade do processo.
- **Painel inferior:** histograma das posições finais. Quanto mais simulações, mais a distribuição se estabiliza e a estimativa de probabilidade fica precisa.

---

## Por que simular mais vezes ajuda?

Com **1 simulação** o resultado é só sorte — pode ganhar ou perder e não diz nada sobre a probabilidade real.  
Com **100 simulações** já dá para ter uma ideia.  
Com **100.000 simulações** a estimativa converge para um valor estável e confiável.

Esse é o princípio da **Lei dos Grandes Números**: quanto mais repetições, mais a média amostral se aproxima da probabilidade verdadeira.

---

## Como executar

```bash
pip install numpy matplotlib
python random_walk.py
```

Os gráficos são salvos automaticamente como arquivos `.png` na mesma pasta.
