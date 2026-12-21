"""Comprueba que los conteos no puentean huecos ni fronteras de identidad/física."""
import unittest

import numpy as np
import pandas as pd

from seleccionar_universo_b3 import contar_en_ventana, pares_disponibles


class ParesB3Test(unittest.TestCase):
    def setUp(self):
        self.fechas = pd.to_datetime(['2024-05-09', '2024-05-10', '2024-05-13', '2024-05-14'])
        self.spy = pd.DataFrame({'Close': [1.] * 4, 'Adj Close': [1.] * 4}, index=self.fechas)

    def test_hueco_de_sesion_no_se_puentea_pero_fin_de_semana_si(self):
        empresa = self.spy.drop(self.fechas[1])
        nodos, pares = pares_disponibles(empresa, self.spy, '2024-05-09', '2024-05-14')
        self.assertEqual(len(nodos), 3)
        self.assertEqual(list(pares), [self.fechas[3]])
        _, completos = pares_disponibles(self.spy, self.spy, '2024-05-09', '2024-05-14')
        self.assertIn(self.fechas[2], completos)

    def test_cada_extremo_exige_positividad_en_empresa_y_spy(self):
        for columna in ('Close', 'Adj Close'):
            for valor in (0., -1., np.nan, np.inf):
                for fuente in ('empresa', 'spy'):
                    with self.subTest(columna=columna, valor=valor, fuente=fuente):
                        empresa, spy = self.spy.copy(), self.spy.copy()
                        (empresa if fuente == 'empresa' else spy).loc[self.fechas[1], columna] = valor
                        _, pares = pares_disponibles(empresa, spy, '2024-05-09', '2024-05-14')
                        self.assertEqual(list(pares), [self.fechas[3]])

    def test_frontera_de_tramo_y_soporte_documental_exigen_ambos_extremos(self):
        _, pares = pares_disponibles(self.spy, self.spy, '2024-05-13', '2024-05-14')
        self.assertEqual(list(pares), [self.fechas[3]])
        episodio = {'ventana_inicio_ut': '2024-05-14', 'ventana_fin_ut': '2024-05-14 23:00:00'}
        self.assertEqual(len(contar_en_ventana(pares, self.spy.index, episodio)), 0)
        episodio['ventana_inicio_ut'] = '2024-05-13'
        self.assertEqual(len(contar_en_ventana(pares, self.spy.index, episodio)), 1)


if __name__ == '__main__':
    unittest.main()
