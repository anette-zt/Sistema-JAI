# -*- coding: utf-8 -*-
"""
Interfaz gráfica (PyQt6) de Sistema JAI.
Reutiliza el cuestionario (cuestionario.py) y el motor de inferencia a través de
salida.evaluar(), así la lógica no se duplica: solo cambia la forma de pedir datos
y mostrar el resultado.
"""
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QFrame, QMessageBox

from cuestionario import PREGUNTAS
from salida import evaluar
from estilos import ESTILO_APLICACION
from componentes_ui import (
    EncabezadoPregunta,
    PanelOpciones,
    BarraNavegacion,
    VistaResultado,
)


class App(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sistema JAI")
        self.resize(1100, 720)
        self.setStyleSheet(ESTILO_APLICACION)

        self.indice = 0
        self.respuestas = []

        self._construir_ui()
        self._conectar_senales()
        self.mostrar_pregunta()

    def _construir_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(36, 24, 36, 24)
        layout.setSpacing(12)

        self.lbl_titulo = QLabel("Sistema JAI")
        self.lbl_titulo.setObjectName("lblTituloApp")
        self.lbl_titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.lbl_subtitulo = QLabel("Evaluación de preferencias VARK y recomendaciones de estudio")
        self.lbl_subtitulo.setObjectName("lblSubtituloApp")
        self.lbl_subtitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(self.lbl_titulo)
        layout.addWidget(self.lbl_subtitulo)

        self.tarjeta = QFrame(self)
        self.tarjeta.setObjectName("tarjeta")
        layout_tarjeta = QVBoxLayout(self.tarjeta)
        layout_tarjeta.setContentsMargins(32, 24, 32, 24)
        layout_tarjeta.setSpacing(14)

        self.encabezado = EncabezadoPregunta(len(PREGUNTAS), self.tarjeta)
        self.panel_opciones = PanelOpciones(self.tarjeta)
        self.navegacion = BarraNavegacion(self.tarjeta)

        self.lbl_instrucciones = QLabel(
            "Instrucciones: elige una opción que mejor te describa y presiona «Siguiente». "
            "Si quieres cambiar una respuesta anterior, usa el botón «Atrás»."
        )
        self.lbl_instrucciones.setWordWrap(True)
        self.lbl_instrucciones.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_instrucciones.setObjectName("lblInstrucciones")

        self.vista_resultado = VistaResultado(self.tarjeta)
        self.vista_resultado.hide()

        layout_tarjeta.addWidget(self.encabezado)
        layout_tarjeta.addWidget(self.panel_opciones)
        layout_tarjeta.addSpacing(8)
        layout_tarjeta.addWidget(self.navegacion)
        layout_tarjeta.addWidget(self.lbl_instrucciones)
        layout_tarjeta.addStretch()
        layout_tarjeta.addWidget(self.vista_resultado, stretch=1)

        layout.addWidget(self.tarjeta, stretch=1)

    def _conectar_senales(self):
        self.navegacion.btn_atras.clicked.connect(self.atras)
        self.navegacion.btn_siguiente.clicked.connect(self.siguiente)
        self.vista_resultado.btn_reiniciar.clicked.connect(self.reiniciar)

    def mostrar_pregunta(self):
        pregunta = PREGUNTAS[self.indice]
        self.encabezado.actualizar(self.indice, pregunta["texto"])

        seleccionada = self.respuestas[self.indice] if self.indice < len(self.respuestas) else -1
        self.panel_opciones.cargar_opciones(pregunta["opciones"], seleccionada)
        self.navegacion.configurar_estado(
            puede_atras=self.indice > 0,
            es_ultima=self.indice == len(PREGUNTAS) - 1,
        )

    def siguiente(self):
        eleccion = self.panel_opciones.opcion_elegida()
        if eleccion == -1:
            QMessageBox.warning(self, "Falta respuesta", "Selecciona una opción para continuar.")
            return

        if self.indice < len(self.respuestas):
            self.respuestas[self.indice] = eleccion
        else:
            self.respuestas.append(eleccion)

        self.indice += 1
        self.lbl_instrucciones.hide()

        if self.indice < len(PREGUNTAS):
            self.mostrar_pregunta()
        else:
            self.mostrar_resultado()

    def atras(self):
        if self.indice > 0:
            self.indice -= 1
            self.mostrar_pregunta()

    def mostrar_resultado(self):
        valores = [PREGUNTAS[i]["opciones"][idx][1] for i, idx in enumerate(self.respuestas)]
        puntajes, texto = evaluar(valores)

        self.encabezado.completar_barra()
        self.panel_opciones.hide()
        self.navegacion.hide()
        self.lbl_instrucciones.hide()

        self.vista_resultado.mostrar_resultado(puntajes, texto)
        self.vista_resultado.show()

    def reiniciar(self):
        self.indice = 0
        self.respuestas.clear()

        self.vista_resultado.hide()
        self.panel_opciones.show()
        self.navegacion.show()
        self.lbl_instrucciones.show()

        self.mostrar_pregunta()


def ejecutar_app():
    app = QApplication.instance() or QApplication(sys.argv)
    ventana = App()
    ventana.showMaximized()
    return app.exec()


if __name__ == "__main__":
    sys.exit(ejecutar_app())