from unittest import TestCase, main

from risco import classificar


class TesteConcentracao(TestCase):
    def test_logo_abaixo_do_limite(self):
        self.assertEqual(classificar(19.9), "DENTRO")

    def test_exatamente_no_limite(self):
        self.assertEqual(classificar(20), "ALERTA")

    def test_acima_do_limite(self):
        self.assertEqual(classificar(22), "ALERTA")

    def test_exposicao_ausente(self):
        self.assertEqual(classificar(None), "SEM DADO")


if __name__ == "__main__":
    main(verbosity=2)
