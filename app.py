#!/usr/bin/env python3
# coding: utf-8
# carregando bibliotecas padrao 
from logging import root
import sqlite3
import ctypes
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk, font

## carregando bibliotecas de terceiros
import sv_ttk

## carregando modulos
from modules.database import BancoDeDados

FR_PRIVATE = 0x10
FR_NOT_ENUM = 0x20

gdi32 = ctypes.WinDLL("gdi32", use_last_error=True)

gdi32.AddFontResourceExW.argtypes = [
    ctypes.c_wchar_p,
    ctypes.c_uint,
    ctypes.c_void_p
]
gdi32.AddFontResourceExW.restype = ctypes.c_int

gdi32.RemoveFontResourceExW.argtypes = [
    ctypes.c_wchar_p,
    ctypes.c_uint,
    ctypes.c_void_p
]
gdi32.RemoveFontResourceExW.restype = ctypes.c_int

FONT_DIR = Path(__file__).resolve().parent / "assets" / "fonts"
registered_fonts = []

### funcoes para registro de fontes
def register_fonts():
    for font_file in FONT_DIR.glob("*.ttf"):
        result = gdi32.AddFontResourceExW(
            str(font_file),
            FR_PRIVATE,
            None
        )

        if result:
            registered_fonts.append(str(font_file))
        else:
            raise ctypes.WinError(ctypes.get_last_error())

def unregister_fonts():
    for font_file in registered_fonts:
        gdi32.RemoveFontResourceExW(
            font_file,
            FR_PRIVATE,
            None
        )



def preparar_fonte(root):
    # Use the actual font family name embedded in the TTF.
    default_font = ("Inter", 10)

    for font_name in font.names(root=root):
        try:
            font.nametofont(font_name, root=root).configure(
                family="Inter",
                size=10
            )
        except tk.TclError:
            pass

    style = ttk.Style(root)
    style.configure(".", font=default_font)

    

PLATAFORMAS = ("Amazon", "Shopee", "Mercado Livre", "Outros")


class Aplicativo:
    def __init__(self, janela: tk.Tk, banco: BancoDeDados) -> None:
        self.janela = janela
        self.banco = banco
        self.encomendas: list[tuple[str, str, str]] = []

        janela.title("Sistema de Controle da Mensageria")
        janela.geometry("1000x650")
        janela.minsize(800, 520)

        estilo = ttk.Style()
        estilo.configure("Treeview", rowheight=27)
        estilo.configure("Treeview.Heading", font=("", 10, "bold"))
        sv_ttk.set_theme("dark")

        self.abas = ttk.Notebook(janela)
        self.abas.pack(fill="both", expand=True, padx=14, pady=14)
        self.aba_recebimento = ttk.Frame(self.abas, padding=14)
        self.aba_pesquisa = ttk.Frame(self.abas, padding=14)
        self.aba_historico = ttk.Frame(self.abas, padding=14)
        self.abas.add(self.aba_recebimento, text="Registrar recebimento")
        self.abas.add(self.aba_pesquisa, text="Consultar encomendas")
        self.abas.add(self.aba_historico, text="Histórico")

        self.montar_aba_recebimento()
        self.montar_aba_pesquisa()
        self.montar_aba_historico()

    def montar_aba_recebimento(self) -> None:
        quadro = self.aba_recebimento
        ttk.Label(
            quadro, text="Novo recebimento", font=("", 16, "bold")
        ).pack(anchor="w", pady=(0, 12))

        campos = ttk.Frame(quadro)
        campos.pack(fill="x")
        ttk.Label(campos, text="Nome do entregador").grid(
            row=0, column=0, sticky="w"
        )
        ttk.Label(campos, text="Quantidade declarada").grid(
            row=0, column=1, sticky="w", padx=(12, 0)
        )
        ttk.Label(campos, text="Quantidade recebida").grid(
            row=0, column=2, sticky="w", padx=(12, 0)
        )
        self.campo_entregador = ttk.Entry(campos, width=34)
        self.campo_quantidade_declarada = ttk.Entry(campos, width=18)
        self.campo_quantidade_recebida = ttk.Entry(campos, width=18)
        self.campo_entregador.grid(row=1, column=0, sticky="ew", pady=(4, 0))
        self.campo_quantidade_declarada.grid(
            row=1, column=1, sticky="ew", padx=(12, 0), pady=(4, 0)
        )
        self.campo_quantidade_recebida.grid(
            row=1, column=2, sticky="ew", padx=(12, 0), pady=(4, 0)
        )
        campos.columnconfigure(0, weight=2)
        campos.columnconfigure(1, weight=1)
        campos.columnconfigure(2, weight=1)

        ttk.Label(
            quadro,
            text="Encomendas (opcional; informe quantas foram identificadas)",
        ).pack(anchor="w", pady=(20, 8))
        formulario_encomenda = ttk.Frame(quadro)
        formulario_encomenda.pack(fill="x")
        self.campo_torre = self.criar_campo_rotulado(
            formulario_encomenda, "Torre", 0, 16
        )
        self.campo_apartamento = self.criar_campo_rotulado(
            formulario_encomenda, "Apartamento", 1, 18
        )
        ttk.Label(formulario_encomenda, text="Plataforma").grid(
            row=0, column=2, sticky="w", padx=(12, 0)
        )
        self.lista_plataformas = ttk.Combobox(
            formulario_encomenda, values=PLATAFORMAS,
            state="readonly", width=20
        )
        self.lista_plataformas.set(PLATAFORMAS[0])
        self.lista_plataformas.grid(
            row=1, column=2, sticky="ew", padx=(12, 0)
        )
        ttk.Button(
            formulario_encomenda,
            text="Adicionar encomenda",
            command=self.adicionar_encomenda,
        ).grid(row=1, column=3, padx=(12, 0))
        formulario_encomenda.columnconfigure(0, weight=1)
        formulario_encomenda.columnconfigure(1, weight=1)

        colunas = ("torre", "apartamento", "plataforma")
        self.tabela_encomendas = ttk.Treeview(
            quadro, columns=colunas, show="headings", height=9
        )
        for coluna, titulo, largura in (
            ("torre", "Torre", 180),
            ("apartamento", "Apartamento", 220),
            ("plataforma", "Plataforma", 220),
        ):
            self.tabela_encomendas.heading(coluna, text=titulo)
            self.tabela_encomendas.column(coluna, width=largura, anchor="w")
        self.tabela_encomendas.pack(fill="both", expand=True, pady=(12, 6))
        ttk.Button(
            quadro, text="Remover selecionada",
            command=self.remover_encomenda,
        ).pack(anchor="w")

        rodape = ttk.Frame(quadro)
        rodape.pack(fill="x", pady=(14, 0))
        self.estado_recebimento = ttk.Label(rodape, text="")
        self.estado_recebimento.pack(side="left")
        ttk.Button(
            rodape,
            text="Salvar recebimento",
            command=self.salvar_recebimento,
        ).pack(side="right")

    @staticmethod
    def criar_campo_rotulado(
        quadro_pai: ttk.Frame, rotulo: str, coluna: int, largura: int
    ) -> ttk.Entry:
        ttk.Label(quadro_pai, text=rotulo).grid(
            row=0, column=coluna, sticky="w",
            padx=(12, 0) if coluna else 0,
        )
        campo = ttk.Entry(quadro_pai, width=largura)
        campo.grid(
            row=1, column=coluna, sticky="ew", pady=(4, 0),
            padx=(12, 0) if coluna else 0,
        )
        return campo

    def adicionar_encomenda(self) -> None:
        torre = self.campo_torre.get().strip()
        apartamento = self.campo_apartamento.get().strip()
        plataforma = self.lista_plataformas.get()
        if not torre or not apartamento or not plataforma:
            messagebox.showwarning(
                "Dados incompletos",
                "Informe a torre, o apartamento e a plataforma.",
                parent=self.janela,
            )
            return
        encomenda = (torre, apartamento, plataforma)
        self.encomendas.append(encomenda)
        self.tabela_encomendas.insert("", "end", values=encomenda)
        self.campo_torre.delete(0, "end")
        self.campo_apartamento.delete(0, "end")
        self.campo_torre.focus_set()

    def remover_encomenda(self) -> None:
        selecionadas = self.tabela_encomendas.selection()
        if not selecionadas:
            return
        for identificador_linha in selecionadas:
            indice = self.tabela_encomendas.index(identificador_linha)
            self.tabela_encomendas.delete(identificador_linha)
            del self.encomendas[indice]

    @staticmethod
    def ler_quantidade(campo: ttk.Entry, rotulo: str) -> int:
        valor_texto = campo.get().strip()
        try:
            valor = int(valor_texto)
        except ValueError as erro:
            raise ValueError(
                f"{rotulo} deve ser um número inteiro."
            ) from erro
        if valor < 0:
            raise ValueError(f"{rotulo} não pode ser negativo.")
        return valor

    def salvar_recebimento(self) -> None:
        entregador = self.campo_entregador.get().strip()
        if not entregador:
            messagebox.showwarning(
                "Dados incompletos",
                "Informe o nome do entregador.",
                parent=self.janela,
            )
            return
        try:
            quantidade_declarada = self.ler_quantidade(
                self.campo_quantidade_declarada, "Quantidade declarada"
            )
            quantidade_recebida = self.ler_quantidade(
                self.campo_quantidade_recebida, "Quantidade recebida"
            )
            if len(self.encomendas) > quantidade_recebida:
                raise ValueError(
                    "A quantidade de encomendas cadastradas não pode "
                    "superar a quantidade recebida."
                )
            self.banco.registrar_recebimento(
                entregador,
                quantidade_declarada,
                quantidade_recebida,
                self.encomendas,
            )
        except ValueError as erro:
            messagebox.showerror(
                "Verifique os dados", str(erro), parent=self.janela
            )
            return
        except sqlite3.Error as erro:
            messagebox.showerror(
                "Erro ao salvar", f"Não foi possível salvar: {erro}",
                parent=self.janela,
            )
            return

        divergencia = quantidade_recebida - quantidade_declarada
        estado = (
            f"Recebimento salvo. Divergência: {divergencia:+d} encomenda(s)."
            if divergencia
            else "Recebimento salvo sem divergência."
        )

        self.estado_recebimento.configure(text=estado)
        self.campo_entregador.delete(0, "end")
        self.campo_quantidade_declarada.delete(0, "end")
        self.campo_quantidade_recebida.delete(0, "end")
        self.encomendas.clear()
        self.tabela_encomendas.delete(
            *self.tabela_encomendas.get_children()
        )
        self.atualizar_historico()
        self.campo_entregador.focus_set()

    def montar_aba_pesquisa(self) -> None:
        quadro = self.aba_pesquisa
        ttk.Label(
            quadro, text="Consultar encomendas", font=("", 16, "bold")
        ).pack(anchor="w", pady=(0, 12))
        controles = ttk.Frame(quadro)
        controles.pack(fill="x", pady=(0, 12))
        ttk.Label(controles, text="Torre").grid(row=0, column=0, sticky="w")
        ttk.Label(controles, text="Apartamento").grid(
            row=0, column=1, sticky="w", padx=(10, 0)
        )
        self.campo_pesquisa_torre = ttk.Entry(controles, width=24)
        self.campo_pesquisa_apartamento = ttk.Entry(controles, width=24)
        self.campo_pesquisa_torre.grid(row=1, column=0, pady=(4, 0))
        self.campo_pesquisa_apartamento.grid(
            row=1, column=1, padx=(10, 0), pady=(4, 0)
        )
        ttk.Button(
            controles,
            text="Pesquisar",
            command=self.pesquisar_encomendas,
        ).grid(row=1, column=2, padx=(10, 0))
        self.tabela_pesquisa = self.criar_tabela(
            quadro,
            (
                ("torre", "Torre", 90),
                ("apartamento", "Apartamento", 110),
                ("plataforma", "Plataforma", 125),
                ("entregador", "Entregador", 150),
                ("criado_em", "Data e hora", 145),
                ("quantidades", "Declaradas / recebidas", 155),
                ("recebimento_id", "Recebimento", 95),
            ),
        )
        self.campo_pesquisa_torre.bind("<Return>", self.pesquisar_ao_pressionar_enter)
        self.campo_pesquisa_apartamento.bind(
            "<Return>", self.pesquisar_ao_pressionar_enter
        )

    def pesquisar_ao_pressionar_enter(self, evento: tk.Event) -> str:
        if evento.widget in (
            self.campo_pesquisa_torre,
            self.campo_pesquisa_apartamento,
        ):
            self.pesquisar_encomendas()
        return "break"

    def pesquisar_encomendas(self) -> None:
        try:
            registros = self.banco.pesquisar_encomendas(
                self.campo_pesquisa_torre.get(),
                self.campo_pesquisa_apartamento.get(),
            )
        except sqlite3.Error as erro:
            messagebox.showerror(
                "Erro na pesquisa", f"Não foi possível pesquisar: {erro}",
                parent=self.janela,
            )
            return
        self.tabela_pesquisa.delete(*self.tabela_pesquisa.get_children())
        for registro in registros:
            self.tabela_pesquisa.insert(
                "",
                "end",
                values=(
                    registro["torre"],
                    registro["apartamento"],
                    registro["plataforma"],
                    registro["entregador"],
                    registro["criado_em"],
                    f'{registro["quantidade_declarada"]} / '
                    f'{registro["quantidade_recebida"]}',
                    registro["recebimento_id"],
                ),
            )

    def montar_aba_historico(self) -> None:
        quadro = self.aba_historico
        ttk.Label(
            quadro, text="Histórico de recebimentos", font=("", 16, "bold")
        ).pack(anchor="w", pady=(0, 12))
        colunas = (
            ("id", "Nº", 65),
            ("entregador", "Entregador", 200),
            ("criado_em", "Data e hora", 180),
            ("declarada", "Declaradas", 130),
            ("recebida", "Recebidas", 130),
            ("divergencia", "Divergência", 130),
        )
        self.tabela_historico = self.criar_tabela(quadro, colunas)
        ttk.Button(
            quadro,
            text="Atualizar histórico",
            command=self.atualizar_historico,
        ).pack(anchor="e", pady=(10, 0))
        self.atualizar_historico()

    @staticmethod
    def criar_tabela(
        quadro_pai: ttk.Frame,
        colunas: tuple[tuple[str, str, int], ...],
    ) -> ttk.Treeview:
        quadro_tabela = ttk.Frame(quadro_pai)
        quadro_tabela.pack(fill="both", expand=True)
        tabela = ttk.Treeview(
            quadro_tabela, columns=tuple(coluna[0] for coluna in colunas),
            show="headings",
        )
        for chave, titulo, largura in colunas:
            tabela.heading(chave, text=titulo)
            tabela.column(chave, width=largura, anchor="w")
        barra_rolagem = ttk.Scrollbar(
            quadro_tabela, orient="vertical", command=tabela.yview
        )
        tabela.configure(yscrollcommand=barra_rolagem.set)
        tabela.pack(side="left", fill="both", expand=True)
        barra_rolagem.pack(side="right", fill="y")
        return tabela

    def atualizar_historico(self) -> None:
        if not hasattr(self, "tabela_historico"):
            return
        try:
            registros = self.banco.historico_recebimentos()
        except sqlite3.Error as erro:
            messagebox.showerror(
                "Erro no histórico", f"Não foi possível carregar: {erro}",
                parent=self.janela,
            )
            return
        self.tabela_historico.delete(*self.tabela_historico.get_children())
        for registro in registros:
            divergencia = (
                registro["quantidade_recebida"]
                - registro["quantidade_declarada"]
            )
            self.tabela_historico.insert(
                "",
                "end",
                values=(
                    registro["id"],
                    registro["entregador"],
                    registro["criado_em"],
                    registro["quantidade_declarada"],
                    registro["quantidade_recebida"],
                    f"{divergencia:+d}",
                ),
            )


def executar() -> None:
    register_fonts()
    janela = tk.Tk()
    preparar_fonte(janela)
    
    banco = BancoDeDados(Path(__file__).with_name("mensageria.db"))
    Aplicativo(janela, banco)

    janela.protocol("WM_DELETE_WINDOW", lambda: (
        unregister_fonts(),
        janela.destroy()
    ))

    janela.mainloop()


if __name__ == "__main__":
    executar()
