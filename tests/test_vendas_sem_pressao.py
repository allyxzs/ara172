import json
import os
import sys
import threading
import unittest
import urllib.error
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from vendas_sem_pressao import core  # noqa: E402
from vendas_sem_pressao.server import criar_servidor  # noqa: E402


class TestNucleo(unittest.TestCase):
    def test_classifica_objecoes(self):
        self.assertEqual(core.classificar_objecao("achei caro demais"), "preço")
        self.assertEqual(core.classificar_objecao("agora não tenho tempo"), "tempo")
        self.assertEqual(core.classificar_objecao("já uso outra empresa"), "concorrência")
        self.assertEqual(core.classificar_objecao("preciso falar com meu chefe"), "autoridade")
        self.assertEqual(core.classificar_objecao("hmm"), "geral")

    def test_resposta_consultiva_nota_alta(self):
        r = core.demo()["respostas"][0]
        self.assertGreaterEqual(r["nota"], 65)
        self.assertEqual(r["alertas"], [])

    def test_pressao_derruba_etica_e_gera_alerta(self):
        r = core.demo()["respostas"][1]
        self.assertEqual(r["componentes"]["etica"], 0)
        self.assertGreaterEqual(len(r["alertas"]), 2)
        self.assertLess(r["nota"], 40)

    def test_funil_conversoes_e_insistencia(self):
        f = core.analisar_funil([
            {"etapa": "conversas", "pessoas": 40, "toques": 40},
            {"etapa": "testes", "pessoas": 10, "toques": 50},
        ])
        self.assertEqual(f["etapas"][1]["conversao_da_anterior"], 25)
        self.assertEqual(f["etapas"][1]["toques_por_pessoa"], 5.0)
        self.assertTrue(any("insistência" in a for a in f["alertas"]))

    def test_funil_invalido(self):
        with self.assertRaises(ValueError):
            core.analisar_funil([{"etapa": "x", "pessoas": -1, "toques": 0}])
        with self.assertRaises(ValueError):
            core.analisar("não é objeto")

    def test_demo_e_grafico_deterministicos(self):
        self.assertEqual(core.relatorio_demo(), core.relatorio_demo())
        self.assertEqual(core.grafico_svg(), core.grafico_svg())
        self.assertIn("Vendas sem Pressão", core.grafico_svg())
        self.assertIn("Nota média", core.relatorio_demo())


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(0)
        cls.base = f"http://127.0.0.1:{cls.servidor.server_address[1]}"
        cls.thread = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, rota):
        with urllib.request.urlopen(self.base + rota, timeout=5) as r:
            return r.status, r.read().decode("utf-8")

    def test_health(self):
        status, corpo = self._get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(corpo), {"ok": True, "agente": "ara172", "porta": 1720})

    def test_pagina_e_demo(self):
        status, corpo = self._get("/")
        self.assertEqual(status, 200)
        self.assertIn("Funil ético", corpo)
        status, corpo = self._get("/api/demo")
        self.assertIn("nota_media", json.loads(corpo))

    def test_post_analisar_e_erros(self):
        dados = json.dumps(core.entrada_demo()).encode("utf-8")
        req = urllib.request.Request(self.base + "/api/analisar", data=dados,
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=5) as r:
            self.assertEqual(r.status, 200)
            self.assertIn("respostas", json.loads(r.read()))
        req = urllib.request.Request(self.base + "/api/analisar", data=b"{quebrado")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(req, timeout=5)
        self.assertEqual(ctx.exception.code, 400)
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self._get("/nada")
        self.assertEqual(ctx.exception.code, 404)


if __name__ == "__main__":
    unittest.main()
