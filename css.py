from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QMessageBox
)

app = QApplication([])

class Formulario(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("Formulario Moderno")
        self.resize(450, 400)

        layout = QVBoxLayout()

        # Título
        titulo = QLabel("Registro de Usuario")
        titulo.setObjectName("titulo")

        layout.addWidget(titulo)

        # Nombre
        self.nombre = QLineEdit()
        self.nombre.setPlaceholderText("Nome")

        layout.addWidget(self.nombre)

        # Apelido
        self.apelido = QLineEdit()
        self.apelido.setPlaceholderText("Apelido")

        layout.addWidget(self.apelido)

        # Gmail
        self.gmail = QLineEdit()
        self.gmail.setPlaceholderText("Gmail")

        layout.addWidget(self.gmail)

        # Domicilio
        self.domicilio = QLineEdit()
        self.domicilio.setPlaceholderText("Domicilio")

        layout.addWidget(self.domicilio)

        # Botón
        botao = QPushButton("Enviar")

        botao.clicked.connect(self.enviar)

        layout.addWidget(botao)

        self.setLayout(layout)

        # CSS / QSS
        self.setStyleSheet("""

            QWidget {
                background-color: #1e1e2f;
            }

            QLabel#titulo {
                color: white;
                font-size: 24px;
                font-weight: bold;
                margin-bottom: 20px;
            }

            QLineEdit {
                background-color: #2d2d44;
                color: white;
                border: 2px solid #3d3d5c;
                border-radius: 10px;
                padding: 10px;
                font-size: 14px;
            }

            QLineEdit:focus {
                border: 2px solid #00bfff;
            }

            QPushButton {
                background-color: #00bfff;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 12px;
                font-size: 16px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #009acd;
            }

            QPushButton:pressed {
                background-color: #0077aa;
            }

        """)

    def enviar(self):

        nome = self.nombre.text()
        apelido = self.apelido.text()
        gmail = self.gmail.text()
        domicilio = self.domicilio.text()

        if nome == "" or apelido == "" or gmail == "" or domicilio == "":

            QMessageBox.warning(
                self,
                "Erro",
                "Preencha todos os campos"
            )

            return

        QMessageBox.information(
            self,
            "Sucesso",
            "Dados enviados com sucesso"
        )

janela = Formulario()

janela.show()

app.exec()