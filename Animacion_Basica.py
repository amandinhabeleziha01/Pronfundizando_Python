from PySide6.QtWidgets import *
from PySide6.QtCore import QPropertyAnimation
from PySide6.QtWidgets import QGraphicsOpacityEffect

app = QApplication([])

class Ventana(QWidget):

    def __init__(self):

        super().__init__()

        self.resize(400, 300)

        self.label = QLabel("Hola PySide", self)

        self.label.move(120, 100)

        efecto = QGraphicsOpacityEffect()

        self.label.setGraphicsEffect(efecto)

        self.animacion = QPropertyAnimation(
            efecto,
            b"opacity"
        )

        self.animacion.setDuration(3000)

        self.animacion.setStartValue(1)

        self.animacion.setEndValue(0)

        self.animacion.start()

ventana = Ventana()

ventana.show()

app.exec()