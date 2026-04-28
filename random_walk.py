import numpy as np
import matplotlib.pyplot as plt

class RandomWalk():

    def jogar_100_vezes(self):
        random_walk = [0]
        for x in range(100):
            step = random_walk[-1]
            dice = np.random.randint(1, 7)
            if dice <= 2:
                step = max(0, step-1)
            elif dice in (3, 4, 5):
                step = step + 1
            else:
                step = step + np.random.randint(1, 7)

            if np.random.rand() <= 0.001:
                step = 0

            random_walk.append(step)
        win = "SIM" if random_walk[-1] >= 60 else "NÃO"
        print(f"Posição final: {random_walk[-1]} | Venceu: {win}")
        return random_walk

    def jogar_n_vezes(self, n):
        all_walks = []
        for _ in range(n):
            all_walks.append(self.jogar_100_vezes())
        ends = [walk[-1] for walk in all_walks]
        prob = np.mean(np.array(ends) >= 60)
        print(f"Chance de ganhar a aposta: {prob:.1%}")
        return all_walks, ends, prob

    def tabela_frequencia(self, ends):
        total = len(ends)
        intervalos = [(0, 15), (15, 30), (30, 45), (45, 61), (61, float("inf"))]

        print(f"\n{'Degrau':<12} {'Freq. Abs.':>12} {'Freq. Acum.':>13} {'Freq. Rel.':>12}")
        print("-" * 52)
        acumulada = 0
        for (inicio, fim) in intervalos:
            freq = sum(1 for v in ends if inicio <= v < fim)
            freq_rel = freq / total
            acumulada += freq_rel
            intervalo = f"[{inicio}, {fim})" if fim != float("inf") else f"[{inicio}, +∞)"
            print(f"{intervalo:<12} {freq:>12} {int(acumulada * total):>13} {freq_rel:>11.1%}")
        print("-" * 52)
        print(f"{'Total':<12} {total:>12}")

    def criar_grafico(self, all_walks, ends, prob):
        fig, (ax1, ax2) = plt.subplots(
            2, 1, figsize=(12, 8),
            gridspec_kw={"height_ratios": [2, 1]},
        )
        fig.suptitle(
            f"Random Walk — {len(all_walks)} simulações  |  Chance de ganhar: {prob:.1%}",
            fontsize=14, fontweight="bold",
        )

        # --- painel superior: evolução de cada caminhada ---
        steps = range(len(all_walks[0]))
        for walk in all_walks:
            ax1.plot(steps, walk, alpha=0.15, linewidth=0.8, color="steelblue")

        # destaca a meta
        ax1.axhline(60, color="crimson", linewidth=1.5, linestyle="--", label="Meta (degrau 60)")
        ax1.set_xlabel("Lançamento")
        ax1.set_ylabel("Degrau")
        ax1.set_title("Evolução das caminhadas (cada linha = uma simulação aleatória)")
        ax1.legend(loc="upper left")
        ax1.set_xlim(0, len(all_walks[0]) - 1)
        ax1.set_ylim(bottom=0)

        # --- painel inferior: distribuição dos resultados finais ---
        ax2.hist(ends, bins=30, color="steelblue", edgecolor="white", linewidth=0.5)
        ax2.axvline(60, color="crimson", linewidth=1.5, linestyle="--", label="Meta (degrau 60)")
        ax2.set_xlabel("Posição final")
        ax2.set_ylabel("Frequência")
        ax2.set_title("Distribuição das posições finais")
        ax2.legend(loc="upper right")

        # anotação da probabilidade na área vencedora
        ymax = ax2.get_ylim()[1]
        ax2.annotate(
            f"{prob:.1%} acima da meta",
            xy=(60, ymax * 0.6),
            xytext=(65, ymax * 0.7),
            arrowprops=dict(arrowstyle="->", color="crimson"),
            color="crimson", fontsize=10,
        )

        plt.tight_layout()
        filename = f"random_walk_{len(all_walks)}_simulacoes.png"
        plt.savefig(filename, dpi=150)
        plt.close()
        print(f"Gráfico salvo em: {filename}")

if __name__ == "__main__":
    
    rw = RandomWalk()
    
    all_walks_1, ends_1, prob_1 = rw.jogar_n_vezes(1)
    all_walks_1000, ends_1000, prob_1000 = rw.jogar_n_vezes(100)    
    # all_walks_10000, ends_10000, prob_10000 = rw.jogar_n_vezes(100000)
    rw.criar_grafico(all_walks_1, ends_1, prob_1)
    rw.criar_grafico(all_walks_1000, ends_1000, prob_1000)
    # rw.criar_grafico(all_walks_10000, ends_10000, prob_10000)
    rw.tabela_frequencia(ends_1000)