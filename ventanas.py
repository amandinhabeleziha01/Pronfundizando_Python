from PySide6.QtWidgets import *

app = QApplication([])

class Ventana(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("Eventos PySide")

        layout = QVBoxLayout()

        self.label = QLabel("Esperando evento")

        boton = QPushButton("Click")

        boton.clicked.connect(self.cambiar)

        layout.addWidget(self.label)
        layout.addWidget(boton)

        self.setLayout(layout)

    def cambiar(self):

        self.label.setText("Botón presionado")

    def mousePressEvent(self, evento):

        print("Mouse clic")

    def keyPressEvent(self, evento):

        print("Tecla:", evento.text())

ventana = Ventana()
ventana.resize(500, 300)
ventana.show()

app.exec()