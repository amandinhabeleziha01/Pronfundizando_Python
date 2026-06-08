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

        self.setWindowTitle("Formulario de Personas")
        self.resize(400, 350)

        # Layout principal
        layout = QVBoxLayout()

        # Título
        titulo = QLabel("Registro de Persona")

        layout.addWidget(titulo)

        # Nombre
        self.nombre = QLineEdit()
        self.nombre.setPlaceholderText("Digite seu nome")

        layout.addWidget(self.nombre)

        # Apelido
        self.apelido = QLineEdit()
        self.apelido.setPlaceholderText("Digite seu apelido")

        layout.addWidget(self.apelido)

        # Gmail
        self.gmail = QLineEdit()
        self.gmail.setPlaceholderText("Digite seu gmail")

        layout.addWidget(self.gmail)

        # Domicilio
        self.domicilio = QLineEdit()
        self.domicilio.setPlaceholderText("Digite seu domicilio")

        layout.addWidget(self.domicilio)

        # Botón enviar
        botao = QPushButton("Enviar")

        botao.clicked.connect(self.enviar)

        layout.addWidget(botao)

        self.setLayout(layout)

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

        mensagem = f"""
Nome: {nome}

Apelido: {apelido}

Gmail: {gmail}

Domicilio: {domicilio}
"""

        QMessageBox.information(
            self,
            "Dados Enviados",
            mensagem
        )

        # Limpiar campos
        self.nombre.clear()
        self.apelido.clear()
        self.gmail.clear()
        self.domicilio.clear()

janela = Formulario()

janela.show()

app.exec()