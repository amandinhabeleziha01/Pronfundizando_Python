from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QComboBox,
    QMessageBox
)

app = QApplication([])

class ConversorTemperatura(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("Conversor de Temperatura")
        self.resize(350, 250)

        # Layout principal
        layout = QVBoxLayout()

        # Título
        titulo = QLabel("Conversor de Temperatura")

        layout.addWidget(titulo)

        # Campo de entrada
        self.entrada = QLineEdit()
        self.entrada.setPlaceholderText("Ingrese temperatura")

        layout.addWidget(self.entrada)

        # ComboBox
        self.combo = QComboBox()

        self.combo.addItems([
            "Celsius → Fahrenheit",
            "Fahrenheit → Celsius"
        ])

        layout.addWidget(self.combo)

        # Botón convertir
        boton = QPushButton("Convertir")

        boton.clicked.connect(self.convertir)

        layout.addWidget(boton)

        # Resultado
        self.resultado = QLabel("Resultado:")

        layout.addWidget(self.resultado)

        self.setLayout(layout)

    def convertir(self):

        try:

            valor = float(self.entrada.text())

            opcion = self.combo.currentText()

            if opcion == "Celsius → Fahrenheit":

                resultado = (valor * 9/5) + 32

                self.resultado.setText(
                    f"{valor} °C = {resultado:.2f} °F"
                )

            else:

                resultado = (valor - 32) * 5/9

                self.resultado.setText(
                    f"{valor} °F = {resultado:.2f} °C"
                )

        except:

            QMessageBox.warning(
                self,
                "Error",
                "Ingrese un número válido"
            )

ventana = ConversorTemperatura()

ventana.show()

app.exec()