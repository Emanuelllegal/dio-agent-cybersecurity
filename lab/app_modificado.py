import os
import sqlite3
import tempfile
import unittest
from contextlib import closing

import app


class LoginSecurityTests(unittest.TestCase):
    def test_login_checks_hash_and_treats_quotes_as_data(self):
        password = "senha-de-teste"
        stored_hash = app.gerar_hash_senha(password)
        original_cwd = os.getcwd()

        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = os.path.join(temp_dir, "banco_de_dados.db")
            with closing(sqlite3.connect(db_path)) as connection:
                connection.execute(
                    "CREATE TABLE usuarios (username TEXT, password_hash TEXT)"
                )
                connection.execute(
                    "INSERT INTO usuarios (username, password_hash) VALUES (?, ?)",
                    ("aluna", stored_hash),
                )
                connection.commit()

            try:
                os.chdir(temp_dir)
                self.assertEqual(
                    app.fazer_login("aluna", password), "Acesso Permitido!"
                )
                self.assertEqual(
                    app.fazer_login("aluna'", "senha-errada"), "Acesso Negado!"
                )
            finally:
                os.chdir(original_cwd)


if __name__ == "__main__":
    unittest.main()
