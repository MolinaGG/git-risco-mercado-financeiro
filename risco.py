"""Regra didática de concentração por emissor, em pontos percentuais."""

LIMITE_PCT = 20


def classificar(exposicao_pct: float | None, limite_pct: float = LIMITE_PCT) -> str:
    """Recebe um percentual como 22 (22%); None indica ausência de dados."""
    if exposicao_pct is None:
        return "SEM DADO"
    if exposicao_pct >= limite_pct:
        return "ALERTA"
    return "DENTRO"
