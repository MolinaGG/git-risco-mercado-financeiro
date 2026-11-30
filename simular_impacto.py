from csv import DictReader
from pathlib import Path

from risco import classificar


def main():
    base_ficticia = Path(__file__).with_name("carteiras.csv")
    with base_ficticia.open(encoding="utf-8", newline="") as arquivo:
        linhas = list(DictReader(arquivo))

    print(f"{'Carteira':<10}{'Exposição':>10}  {'Limite 25%':<12}{'Limite 20%':<12}")
    novos_alertas = []
    for linha in linhas:
        id_ = linha["carteira"]
        exposicao = float(linha["exposicao_pct"])
        anterior = classificar(exposicao, limite_pct=25)
        proposta = classificar(exposicao, limite_pct=20)
        percentual = f"{exposicao:g}%".replace(".", ",")
        print(f"{id_:<10}{percentual:>10}  {anterior:<12}{proposta:<12}")
        if anterior == "DENTRO" and proposta == "ALERTA":
            novos_alertas.append(id_)

    print(f"\nNovos alertas: {len(novos_alertas)} de {len(linhas)} ({', '.join(novos_alertas)}).")


if __name__ == "__main__":
    main()
