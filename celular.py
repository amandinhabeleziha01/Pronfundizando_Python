import sys
import os
import sqlite3

from datetime import datetime

from PySide6.QtWidgets import *
from PySide6.QtCore import *
from PySide6.QtGui import *

from PySide6.QtMultimedia import *
from PySide6.QtWebEngineWidgets import *

# ==========================================
# APP
# ==========================================

app = QApplication(sys.argv)

# ==========================================
# DATABASE
# ==========================================

conexao = sqlite3.connect("celular.db")

cursor = conexao.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS contatos(

    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT

)

""")

conexao.commit()

# ==========================================
# CELULAR
# ==========================================

class Celular(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle(
            "📱 CELULAR VIRTUAL"
        )

        self.setFixedSize(400, 800)

        # ==========================================
        # LAYOUT PRINCIPAL
        # ==========================================

        layout_principal = QVBoxLayout()

        # ==========================================
        # BARRA SUPERIOR
        # ==========================================

        self.barra = QLabel()

        self.barra.setAlignment(
            Qt.AlignCenter
        )

        layout_principal.addWidget(
            self.barra
        )

        # RELÓGIO
        self.timer = QTimer()

        self.timer.timeout.connect(
            self.atualizar_hora
        )

        self.timer.start(1000)

        self.atualizar_hora()

        # ==========================================
        # TELAS
        # ==========================================

        self.telas = QStackedWidget()

        layout_principal.addWidget(
            self.telas
        )

        self.setLayout(
            layout_principal
        )

        # ==========================================
        # HOME
        # ==========================================

        self.home = QWidget()

        home_layout = QVBoxLayout()

        titulo = QLabel(
            "📱 MEU CELULAR"
        )

        titulo.setAlignment(
            Qt.AlignCenter
        )

        titulo.setStyleSheet(
            "font-size:30px;"
            "font-weight:bold;"
        )

        home_layout.addWidget(
            titulo
        )

        # WALLPAPER
        wallpaper = QLabel()

        pixmap = QPixmap(
            "wallpaper.jpg"
        )

        wallpaper.setPixmap(

            pixmap.scaled(
                250,
                250,
                Qt.KeepAspectRatio
            )

        )

        wallpaper.setAlignment(
            Qt.AlignCenter
        )

        home_layout.addWidget(
            wallpaper
        )

        # GRID APPS
        grid = QGridLayout()

        apps = [

            ("🧮 Calculadora",
             self.abrir_calc),

            ("📒 Agenda",
             self.abrir_agenda),

            ("🌐 Navegador",
             self.abrir_browser),

            ("🎵 Música",
             self.abrir_music),

            ("💬 Mensagens",
             self.abrir_msg),

            ("⚙ Config",
             self.abrir_config),

        ]

        linha = 0
        coluna = 0

        for texto, funcao in apps:

            botao = QPushButton(texto)

            botao.setFixedSize(
                160,
                90
            )

            botao.clicked.connect(
                funcao
            )

            grid.addWidget(
                botao,
                linha,
                coluna
            )

            coluna += 1

            if coluna > 1:

                coluna = 0

                linha += 1

        home_layout.addLayout(grid)

        self.home.setLayout(
            home_layout
        )

        # ==========================================
        # CALCULADORA
        # ==========================================

        self.calc = QWidget()

        calc_layout = QVBoxLayout()

        titulo_calc = QLabel(
            "🧮 CALCULADORA"
        )

        titulo_calc.setAlignment(
            Qt.AlignCenter
        )

        calc_layout.addWidget(
            titulo_calc
        )

        self.display = QLineEdit()

        calc_layout.addWidget(
            self.display
        )

        botoes_layout = QGridLayout()

        botoes = [

            "7","8","9","/",
            "4","5","6","*",
            "1","2","3","-",
            "0",".","=","+"

        ]

        linha = 0
        coluna = 0

        for texto in botoes:

            botao = QPushButton(texto)

            botao.clicked.connect(

                lambda checked,
                t=texto:

                self.clicar_calc(t)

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

        calc_layout.addLayout(
            botoes_layout
        )

        voltar = QPushButton(
            "⬅ Voltar"
        )

        voltar.clicked.connect(
            self.ir_home
        )

        calc_layout.addWidget(
            voltar
        )

        self.calc.setLayout(
            calc_layout
        )

        # ==========================================
        # AGENDA
        # ==========================================

        self.agenda = QWidget()

        agenda_layout = QVBoxLayout()

        titulo_agenda = QLabel(
            "📒 AGENDA"
        )

        titulo_agenda.setAlignment(
            Qt.AlignCenter
        )

        agenda_layout.addWidget(
            titulo_agenda
        )

        self.input_nome = QLineEdit()

        self.input_nome.setPlaceholderText(
            "Nome do contato"
        )

        agenda_layout.addWidget(
            self.input_nome
        )

        adicionar = QPushButton(
            "Adicionar"
        )

        adicionar.clicked.connect(
            self.adicionar_contato
        )

        agenda_layout.addWidget(
            adicionar
        )

        self.lista = QListWidget()

        agenda_layout.addWidget(
            self.lista
        )

        self.carregar_contatos()

        voltar_agenda = QPushButton(
            "⬅ Voltar"
        )

        voltar_agenda.clicked.connect(
            self.ir_home
        )

        agenda_layout.addWidget(
            voltar_agenda
        )

        self.agenda.setLayout(
            agenda_layout
        )

        # ==========================================
        # NAVEGADOR
        # ==========================================

        self.browser_page = QWidget()

        browser_layout = QVBoxLayout()

        self.browser = QWebEngineView()

        self.browser.setUrl(
            QUrl(
                "https://www.google.com"
            )
        )

        browser_layout.addWidget(
            self.browser
        )

        voltar_browser = QPushButton(
            "⬅ Voltar"
        )

        voltar_browser.clicked.connect(
            self.ir_home
        )

        browser_layout.addWidget(
            voltar_browser
        )

        self.browser_page.setLayout(
            browser_layout
        )

        # ==========================================
        # PLAYER MUSICA
        # ==========================================

        self.music = QWidget()

        music_layout = QVBoxLayout()

        titulo_music = QLabel(
            "🎵 PLAYER"
        )

        titulo_music.setAlignment(
            Qt.AlignCenter
        )

        music_layout.addWidget(
            titulo_music
        )

        # CAPA
        imagem_music = QLabel()

        capa = QPixmap(
            "silfarley.jpg"
        )

        imagem_music.setPixmap(

            capa.scaled(
                250,
                250,
                Qt.KeepAspectRatio
            )

        )

        imagem_music.setAlignment(
            Qt.AlignCenter
        )

        music_layout.addWidget(
            imagem_music
        )

        # PLAYER
        self.player = QMediaPlayer()

        self.audio = QAudioOutput()

        self.player.setAudioOutput(
            self.audio
        )

        # TOCAR
        tocar = QPushButton(
            "▶ TOCAR"
        )

        tocar.clicked.connect(
            self.tocar_musica
        )

        music_layout.addWidget(
            tocar
        )

        # PAUSAR
        pausar = QPushButton(
            "⏸ PAUSAR"
        )

        pausar.clicked.connect(
            self.player.pause
        )

        music_layout.addWidget(
            pausar
        )

        # PARAR
        parar = QPushButton(
            "⏹ PARAR"
        )

        parar.clicked.connect(
            self.player.stop
        )

        music_layout.addWidget(
            parar
        )

        # VOLUME
        texto_volume = QLabel(
            "Volume"
        )

        texto_volume.setAlignment(
            Qt.AlignCenter
        )

        music_layout.addWidget(
            texto_volume
        )

        volume = QSlider(
            Qt.Horizontal
        )

        volume.setMinimum(0)

        volume.setMaximum(100)

        volume.setValue(50)

        volume.valueChanged.connect(
            self.mudar_volume
        )

        music_layout.addWidget(
            volume
        )

        voltar_music = QPushButton(
            "⬅ Voltar"
        )

        voltar_music.clicked.connect(
            self.ir_home
        )

        music_layout.addWidget(
            voltar_music
        )

        self.music.setLayout(
            music_layout
        )

        # ==========================================
        # MENSAGENS
        # ==========================================

        self.msg = QWidget()

        msg_layout = QVBoxLayout()

        titulo_msg = QLabel(
            "💬 MENSAGENS"
        )

        titulo_msg.setAlignment(
            Qt.AlignCenter
        )

        msg_layout.addWidget(
            titulo_msg
        )

        self.caixa_msg = QTextEdit()

        msg_layout.addWidget(
            self.caixa_msg
        )

        enviar = QPushButton(
            "Enviar"
        )

        enviar.clicked.connect(
            self.enviar_msg
        )

        msg_layout.addWidget(
            enviar
        )

        voltar_msg = QPushButton(
            "⬅ Voltar"
        )

        voltar_msg.clicked.connect(
            self.ir_home
        )

        msg_layout.addWidget(
            voltar_msg
        )

        self.msg.setLayout(
            msg_layout
        )

        # ==========================================
        # CONFIG
        # ==========================================

        self.config = QWidget()

        config_layout = QVBoxLayout()

        titulo_config = QLabel(
            "⚙ CONFIG"
        )

        titulo_config.setAlignment(
            Qt.AlignCenter
        )

        config_layout.addWidget(
            titulo_config
        )

        animar = QPushButton(
            "✨ Animar Tela"
        )

        animar.clicked.connect(
            self.animacao
        )

        config_layout.addWidget(
            animar
        )

        voltar_config = QPushButton(
            "⬅ Voltar"
        )

        voltar_config.clicked.connect(
            self.ir_home
        )

        config_layout.addWidget(
            voltar_config
        )

        self.config.setLayout(
            config_layout
        )

        # ==========================================
        # ADICIONAR TELAS
        # ==========================================

        self.telas.addWidget(self.home)
        self.telas.addWidget(self.calc)
        self.telas.addWidget(self.agenda)
        self.telas.addWidget(self.browser_page)
        self.telas.addWidget(self.music)
        self.telas.addWidget(self.msg)
        self.telas.addWidget(self.config)

        # ==========================================
        # CSS
        # ==========================================

        self.setStyleSheet("""

            QWidget {

                background-color: #111827;
                color: white;
                font-size: 16px;

            }

            QPushButton {

                background-color: #2563eb;
                border-radius: 18px;
                padding: 12px;
                font-weight: bold;

            }

            QPushButton:hover {

                background-color: #1d4ed8;

            }

            QLineEdit,
            QTextEdit,
            QListWidget {

                background-color: #1f2937;
                border-radius: 10px;
                padding: 10px;

            }

        """)

    # ==========================================
    # RELÓGIO
    # ==========================================

    def atualizar_hora(self):

        hora = datetime.now().strftime(
            "%H:%M:%S"
        )

        self.barra.setText(
            f"{hora}   📶 WiFi   🔋100%"
        )

    # ==========================================
    # NAVEGAÇÃO
    # ==========================================

    def abrir_calc(self):
        self.telas.setCurrentWidget(self.calc)

    def abrir_agenda(self):
        self.telas.setCurrentWidget(self.agenda)

    def abrir_browser(self):
        self.telas.setCurrentWidget(self.browser_page)

    def tocar_musica(self):

        caminho = os.path.join(
            os.path.dirname(__file__),
            "silfarley.wav"
        )

        if not os.path.exists(caminho):
            QMessageBox.warning(
                self,
                "Erro",
                f"Não encontrado:\n{caminho}"
            )

            return

        self.player.setSource(
            QUrl.fromLocalFile(caminho)
        )

        self.audio.setVolume(1.0)

        self.player.play()
    def abrir_msg(self):
        self.telas.setCurrentWidget(self.msg)

    def abrir_config(self):
        self.telas.setCurrentWidget(self.config)

    def ir_home(self):
        self.telas.setCurrentWidget(self.home)

    # ==========================================
    # CALCULADORA
    # ==========================================

    def clicar_calc(self, texto):

        if texto == "=":

            try:

                resultado = eval(
                    self.display.text()
                )

                self.display.setText(
                    str(resultado)
                )

            except:

                self.display.setText(
                    "Erro"
                )

        else:

            self.display.setText(
                self.display.text() + texto
            )

    # ==========================================
    # AGENDA
    # ==========================================

    def adicionar_contato(self):

        nome = self.input_nome.text()

        if nome:

            self.lista.addItem(nome)

            cursor.execute(

                "INSERT INTO contatos(nome) VALUES(?)",

                (nome,)

            )

            conexao.commit()

            self.input_nome.clear()

    def carregar_contatos(self):

        cursor.execute(
            "SELECT nome FROM contatos"
        )

        contatos = cursor.fetchall()

        for contato in contatos:

            self.lista.addItem(
                contato[0]
            )

    # ==========================================
    # MUSICA
    # ==========================================

    def tocar_musica(self):

        caminho = os.path.join(
            os.getcwd(),
            "silfarley.wav"
        )

        print(caminho)

        if not os.path.exists(caminho):

            QMessageBox.warning(
                self,
                "Erro",
                f"Arquivo não encontrado:\n{caminho}"
            )

            return

        self.player.setSource(
            QUrl.fromLocalFile(caminho)
        )

        self.audio.setVolume(1.0)

        self.player.play()

        QMessageBox.information(
            self,
            "Player",
            "Música tocando 🎵"
        )

    def mudar_volume(self, valor):

        self.audio.setVolume(
            valor / 100
        )

    # ==========================================
    # MENSAGENS
    # ==========================================

    def enviar_msg(self):

        QMessageBox.information(
            self,
            "Mensagem",
            "Mensagem enviada 📩"
        )

    # ==========================================
    # ANIMAÇÃO
    # ==========================================

    def animacao(self):

        self.animation = QPropertyAnimation(
            self,
            b"windowOpacity"
        )

        self.animation.setDuration(
            1000
        )

        self.animation.setStartValue(
            0.5
        )

        self.animation.setEndValue(
            1
        )

        self.animation.start()

# ==========================================
# EXECUTAR
# ==========================================

janela = Celular()

janela.show()

app.exec()