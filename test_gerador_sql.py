import unittest

from gerador_sql import gerar_delete, gerar_insert, gerar_update


class TestGeradorSql(unittest.TestCase):
    def test_insert(self):
        sql = gerar_insert("usuarios", {"nome": "Ana", "email": "ana@exemplo.com"})
        self.assertEqual(
            sql,
            "INSERT INTO usuarios (nome, email) VALUES ('Ana', 'ana@exemplo.com');",
        )

    def test_update_com_where(self):
        sql = gerar_update("usuarios", {"email": "ana.nova@exemplo.com"}, "id = 1")
        self.assertEqual(
            sql, "UPDATE usuarios SET email = 'ana.nova@exemplo.com' WHERE id = 1;"
        )

    def test_update_sem_where_recusa(self):
        with self.assertRaises(ValueError):
            gerar_update("usuarios", {"email": "x@exemplo.com"}, "")

    def test_delete_sem_where_recusa(self):
        with self.assertRaises(ValueError):
            gerar_delete("usuarios", "")


if __name__ == "__main__":
    unittest.main()
