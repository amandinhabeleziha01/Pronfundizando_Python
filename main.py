from PySide6.QtWidgets import *
from PySide6.QtCore import Qt
from datetime import datetime

app = QApplication([])

class Celular(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("Meu Celular")

        self.setFixedSize(360, 700)

        # Layout principal
        layout_principal = QVBoxLayout()

        # Barra superior
        hora = datetime.now().strftime("%H:%M")

        self.barra = QLabel(
            f"{hora}    📶 WiFi    🔋100%"
        )

        self.barra.setAlignment(Qt.AlignCenter)

        self.barra.setObjectName("barra")

        layout_principal.addWidget(self.barra)

        # Sistema de telas
        self.telas = QStackedWidget()

        # Home
        self.home = QWidget()

        home_layout = QVBoxLayout()

        titulo = QLabel("Tela Inicial")

        titulo.setAlignment(Qt.AlignCenter)

        titulo.setObjectName("titulo")

        home_layout.addWidget(titulo)

        # Grid apps
        grid = QGridLayout()

        apps = [
            ("🧮 Calculadora", self.abrir_calculadora),
            ("📒 Agenda", self.abrir_agenda),
            ("⚙ Config", self.abrir_config),
        ]

        linha = 0
        coluna = 0

        for texto, funcao in apps:

            botao = QPushButton(texto)

            botao.setFixedSize(140, 90)

            botao.clicked.connect(funcao)

            grid.addWidget(botao, linha, coluna)

            coluna += 1

            if coluna > 1:
                coluna = 0
                linha += 1

        home_layout.addLayout(grid)

        self.home.setLayout(home_layout)

        # =========================
        # CALCULADORA
        # =========================

        self.calculadora = QWidget()

        calc_layout = QVBoxLayout()

        titulo_calc = QLabel("Calculadora")

        titulo_calc.setAlignment(Qt.AlignCenter)

        calc_layout.addWidget(titulo_calc)

        self.display = QLineEdit()

        calc_layout.addWidget(self.display)

        botoes_layout = QGridLayout()

        botoes = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "0", ".", "=", "+"
        ]

        linha = 0
        coluna = 0

        for texto in botoes:

            botao = QPushButton(texto)

            botao.clicked.connect(
                lambda checked, t=texto:
                self.clicar_calculadora(t)
            )

            botoes_layout.addWidget(
                botao,
                linha,
                coluna
            )

            coluna += 1

            if coluna > 3:
                coluna = 0
                linha += 1

        calc_layout.addLayout(botoes_layout)

        voltar = QPushButton("⬅ Voltar")

        voltar.clicked.connect(self.ir_home)

        calc_layout.addWidget(voltar)

        self.calculadora.setLayout(calc_layout)

        # =========================
        # AGENDA
        # =========================

        self.agenda = QWidget()

        agenda_layout = QVBoxLayout()

        titulo_agenda = QLabel("Agenda")

        titulo_agenda.setAlignment(Qt.AlignCenter)

        agenda_layout.addWidget(titulo_agenda)

        self.input_nome = QLineEdit()

        self.input_nome.setPlaceholderText(
            "Nome"
        )

        agenda_layout.addWidget(self.input_nome)

        adicionar = QPushButton("Adicionar")

        adicionar.clicked.connect(
            self.adicionar_contato
        )

        agenda_layout.addWidget(adicionar)

        self.lista = QListWidget()

        agenda_layout.addWidget(self.lista)

        voltar2 = QPushButton("⬅ Voltar")

        voltar2.clicked.connect(self.ir_home)

        agenda_layout.addWidget(voltar2)

        self.agenda.setLayout(agenda_layout)

        # =========================
        # CONFIG
        # =========================

        self.config = QWidget()

        config_layout = QVBoxLayout()

        titulo_config = QLabel("Configurações")

        titulo_config.setAlignment(Qt.AlignCenter)

        config_layout.addWidget(titulo_config)

        texto = QLabel(
            "Sistema funcionando"
        )

        texto.setAlignment(Qt.AlignCenter)

        config_layout.addWidget(texto)

        voltar3 = QPushButton("⬅ Voltar")

        voltar3.clicked.connect(self.ir_home)

        config_layout.addWidget(voltar3)

        self.config.setLayout(config_layout)

        # Adicionar telas
        self.telas.addWidget(self.home)
        self.telas.addWidget(self.calculadora)
        self.telas.addWidget(self.agenda)
        self.telas.addWidget(self.config)

        layout_principal.addWidget(self.telas)

        self.setLayout(layout_principal)

        # CSS
        self.setStyleSheet("""

            QWidget {
                background-color: #111827;
                color: white;
                font-size: 16px;
            }

            QLabel#barra {
                background-color: #1f2937;
                border-radius: 10px;
                padding: 10px;
                margin-bottom: 10px;
            }

            QLabel#titulo {
                font-size: 24px;
                font-weight: bold;
                margin: 20px;
            }

            QPushButton {
                background-color: #2563eb;
                border-radius: 15px;
                padding: 12px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #1d4ed8;
            }

            QLineEdit {
                background-color: #1f2937;
                border: 2px solid #374151;
                border-radius: 10px;
                padding: 10px;
            }

            QListWidget {
                background-color: #1f2937;
                border-radius: 10px;
            }

        """)

    # =========================
    # NAVEGAÇÃO
    # =========================

    def abrir_calculadora(self):

        self.telas.setCurrentWidget(
            self.calculadora
        )

    def abrir_agenda(self):

        self.telas.setCurrentWidget(
            self.agenda
        )

    def abrir_config(self):

        self.telas.setCurrentWidget(
            self.config
        )

    def ir_home(self):

        self.telas.setCurrentWidget(
            self.home
        )

    # =========================
    # CALCULADORA
    # =========================

    def clicar_calculadora(self, texto):

        if texto == "=":

            try:

                resultado = eval(
                    self.display.text()
                )

                self.display.setText(
                    str(resultado)
                )

            except:

                self.display.setText("Erro")

        else:

            self.display.setText(
                self.display.text() + texto
            )

    # =========================
    # AGENDA
    # =========================

    def adicionar_contato(self):

        nome = self.input_nome.text()

        if nome:

            self.lista.addItem(nome)

            self.input_nome.clear()

janela = Celular()

janela.show()

app.exec()