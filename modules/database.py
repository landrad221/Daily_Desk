from pathlib import Path
import sqlite3


class BancoDeDados:
    def __init__(self, caminho: str | Path = "db/mensageria.db") -> None:
        self.caminho = Path(caminho)
        with self.conectar() as conexao:
            conexao.executescript(
                """
                CREATE TABLE IF NOT EXISTS recebimentos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    entregador TEXT NOT NULL,
                    quantidade_declarada INTEGER NOT NULL,
                    quantidade_recebida INTEGER NOT NULL,
                    criado_em TEXT NOT NULL DEFAULT (
                        strftime('%Y-%m-%d %H:%M:%S', 'now', 'localtime')
                    )
                );
                CREATE TABLE IF NOT EXISTS encomendas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    recebimento_id INTEGER NOT NULL
                        REFERENCES recebimentos(id) ON DELETE CASCADE,
                    torre TEXT NOT NULL,
                    apartamento TEXT NOT NULL,
                    plataforma TEXT NOT NULL
                );
                """
            )

    def conectar(self) -> sqlite3.Connection:
        conexao = sqlite3.connect(self.caminho)
        conexao.row_factory = sqlite3.Row
        conexao.execute("PRAGMA foreign_keys = ON")
        return conexao

    def registrar_recebimento(
        self,
        entregador: str,
        quantidade_declarada: int,
        quantidade_recebida: int,
        encomendas: list[tuple[str, str, str]],
    ) -> int:
        with self.conectar() as conexao:
            cursor_sql = conexao.execute(
                """
                INSERT INTO recebimentos
                    (entregador, quantidade_declarada, quantidade_recebida)
                VALUES (?, ?, ?)
                """,
                (entregador, quantidade_declarada, quantidade_recebida),
            )
            if cursor_sql.lastrowid is None:
                raise sqlite3.DatabaseError("O recebimento não recebeu um ID.")
            id_recebimento = cursor_sql.lastrowid
            conexao.executemany(
                """
                INSERT INTO encomendas
                    (recebimento_id, torre, apartamento, plataforma)
                VALUES (?, ?, ?, ?)
                """,
                [
                    (id_recebimento, torre, apartamento, plataforma)
                    for torre, apartamento, plataforma in encomendas
                ],
            )
        return id_recebimento

    def pesquisar_encomendas(
        self, torre: str = "", apartamento: str = ""
    ) -> list[sqlite3.Row]:
        with self.conectar() as conexao:
            return list(
                conexao.execute(
                    """
                    SELECT e.torre, e.apartamento, e.plataforma,
                           r.id AS recebimento_id, r.entregador,
                           r.quantidade_declarada, r.quantidade_recebida,
                           r.criado_em
                    FROM encomendas e
                    JOIN recebimentos r ON r.id = e.recebimento_id
                    WHERE e.torre LIKE ? AND e.apartamento LIKE ?
                    ORDER BY r.criado_em DESC, e.id DESC
                    """,
                    (f"%{torre.strip()}%", f"%{apartamento.strip()}%"),
                ).fetchall()
            )

    def historico_recebimentos(self) -> list[sqlite3.Row]:
        with self.conectar() as conexao:
            return list(
                conexao.execute(
                    """
                    SELECT id, entregador, quantidade_declarada,
                           quantidade_recebida, criado_em
                    FROM recebimentos
                    ORDER BY id DESC
                    """
                ).fetchall()
            )
