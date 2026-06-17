import pandas as pd
import matplotlib.pyplot as plt


def main():
    df = pd.read_csv("soja_brasil.csv")
    print(df.head())
    print()
    print(df.describe())

    df.plot(x="Ano", y="Produtividade_kg_ha", marker="o", figsize=(8, 5))
    plt.title("Produtividade de Soja no Brasil")
    plt.xlabel("Ano")
    plt.ylabel("Produtividade (kg/ha)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("produtividade.png")
    print("Gráfico salvo em produtividade.png")


if __name__ == "__main__":
    main()
