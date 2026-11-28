# -*- coding: utf-8 -*-
"""
Componentes gráficos reutilizables en PyQt6 para el cuestionario y resultados,
incluyendo gráficas de barras y pastel con porcentajes.
"""
import html
from PyQt6.QtCore import Qt, QRectF
from PyQt6.QtGui import QPainter, QColor, QPen, QFont
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QProgressBar,
    QRadioButton,
    QButtonGroup,
    QPushButton,
    QTextEdit,
)

from base_conocimiento import NOMBRES_MODALIDAD

COLORES_MODALIDAD = {
    "visual": QColor("#1d4ed8"),         # Azul intenso
    "auditivo": QColor("#3b82f6"),       # Azul medio
    "lectoescritura": QColor("#64748b"), # Gris pizarra
    "kinestesico": QColor("#94a3b8"),    # Gris azulado suave
}


def _texto_a_html(texto_plano):
    """Formatea la salida plana de salida.py con mejor espaciado y jerarquía."""
    bloques = []
    for linea in texto_plano.splitlines():
        limpia = linea.strip()
        if not limpia:
            bloques.append('<div style="height: 10px;"></div>')
            continue

        esc = html.escape(linea)
        if limpia.startswith("PUNTAJES:"):
            bloques.append(
                f'<p style="margin: 0 0 8px 0; line-height: 1.55; color: #1e293b; font-size: 14px;">'
                f'<strong style="color: #1d4ed8;">PUNTAJES:</strong>{html.escape(linea.split(":", 1)[1])}</p>'
            )
        elif limpia.startswith("PREFERENCIA PREDOMINANTE:") or limpia.startswith("PERFIL:"):
            prefijo, resto = limpia.split(":", 1)
            bloques.append(
                f'<p style="margin: 0 0 10px 0; line-height: 1.55; color: #0f172a; font-size: 14.5px;">'
                f'<strong style="color: #0f172a;">{html.escape(prefijo)}:</strong>'
                f'<strong style="color: #1d4ed8;">{html.escape(resto)}</strong></p>'
            )
        elif limpia.startswith("RECURSOS ASOCIADOS") or limpia.startswith("RECOMENDACIONES:"):
            bloques.append(
                f'<p style="margin: 12px 0 6px 0; line-height: 1.45; color: #1e3a8a; '
                f'font-size: 13.5px; font-weight: 700; letter-spacing: 0.4px;">{esc}</p>'
            )
        elif limpia.startswith("Fuente:"):
            bloques.append(
                f'<p style="margin: 2px 0 12px 26px; line-height: 1.45; color: #64748b; '
                f'font-size: 12.5px; font-style: italic;">{esc}</p>'
            )
        elif limpia.startswith("Nota:"):
            bloques.append(
                f'<p style="margin: 10px 0 0 0; padding: 10px 14px; background-color: #f1f5f9; '
                f'border-left: 3px solid #3b82f6; border-radius: 4px; line-height: 1.5; '
                f'color: #475569; font-size: 12.5px;">{esc}</p>'
            )
        elif linea.startswith("  ") and not limpia[0].isdigit():
            bloques.append(
                f'<p style="margin: 3px 0 8px 18px; line-height: 1.5; color: #334155; font-size: 13.5px;">'
                f'{limpia}</p>'
            )
        else:
            bloques.append(
                f'<p style="margin: 6px 0 2px 10px; line-height: 1.55; color: #0f172a; font-size: 14px;">'
                f'{esc}</p>'
            )

    return (
        '<div style="font-family: \'Inter\', \'Segoe UI\', \'Roboto\', Arial, sans-serif;">'
        + "".join(bloques)
        + "</div>"
    )


class EncabezadoPregunta(QWidget):
    """Muestra el contador de pregunta, la barra de progreso y el texto de la pregunta."""

    def __init__(self, total_preguntas, parent=None):
        super().__init__(parent)
        self.total_preguntas = total_preguntas

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        self.lbl_progreso = QLabel()
        self.lbl_progreso.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_progreso.setObjectName("lblProgreso")

        self.barra = QProgressBar()
        self.barra.setRange(0, total_preguntas)
        self.barra.setTextVisible(False)
        self.barra.setFixedHeight(12)

        self.lbl_pregunta = QLabel()
        self.lbl_pregunta.setWordWrap(True)
        self.lbl_pregunta.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_pregunta.setObjectName("lblPregunta")

        layout.addWidget(self.lbl_progreso)
        layout.addWidget(self.barra)
        layout.addWidget(self.lbl_pregunta)

    def actualizar(self, indice, texto_pregunta):
        self.lbl_progreso.setText(f"Pregunta {indice + 1} de {self.total_preguntas}")
        self.barra.setValue(indice)
        self.lbl_pregunta.setText(texto_pregunta)

    def completar_barra(self):
        self.barra.setValue(self.total_preguntas)
        self.lbl_pregunta.setText("Resultados y distribución de estilos")


class PanelOpciones(QWidget):
    """Renderiza y gestiona las opciones tipo radio button de una pregunta."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.layout_opciones = QVBoxLayout(self)
        self.layout_opciones.setContentsMargins(24, 12, 24, 12)
        self.layout_opciones.setSpacing(18)
        self.grupo = QButtonGroup(self)

    def limpiar(self):
        for btn in self.grupo.buttons():
            self.grupo.removeButton(btn)
        while self.layout_opciones.count():
            item = self.layout_opciones.takeAt(0)
            if item is not None:
                widget = item.widget()
                if widget is not None:
                    widget.deleteLater()

    def cargar_opciones(self, opciones, seleccionada=-1):
        self.limpiar()
        for i, (texto, _) in enumerate(opciones):
            rb = QRadioButton(texto)
            if i == seleccionada:
                rb.setChecked(True)
            self.grupo.addButton(rb, i)
            self.layout_opciones.addWidget(rb)

    def opcion_elegida(self):
        return self.grupo.checkedId()


class BarraNavegacion(QWidget):
    """Botones Atrás y Siguiente."""

    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(16)

        self.btn_atras = QPushButton("Atrás")
        self.btn_atras.setCursor(Qt.CursorShape.PointingHandCursor)

        self.btn_siguiente = QPushButton("Siguiente")
        self.btn_siguiente.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_siguiente.setObjectName("btnPrimario")

        layout.addStretch()
        layout.addWidget(self.btn_atras)
        layout.addWidget(self.btn_siguiente)
        layout.addStretch()

    def configurar_estado(self, puede_atras, es_ultima):
        self.btn_atras.setEnabled(puede_atras)
        self.btn_siguiente.setText("Ver resultado" if es_ultima else "Siguiente")


class GraficaPuntajes(QWidget):
    """Dibuja una gráfica de barras y una gráfica de pastel con porcentajes."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.puntajes = {}
        self.setMinimumHeight(240)

    def establecer_puntajes(self, puntajes):
        self.puntajes = dict(puntajes)
        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)
        if not self.puntajes:
            return

        total = sum(self.puntajes.values())
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        ancho = self.width()
        alto = self.height()
        mitad_x = ancho // 2

        painter.setPen(QPen(QColor("#cbd5e1"), 1))
        painter.setBrush(QColor("#ffffff"))
        painter.drawRoundedRect(QRectF(1, 1, ancho - 2, alto - 2), 10, 10)

        painter.setPen(QPen(QColor("#e2e8f0"), 1))
        painter.drawLine(mitad_x, 16, mitad_x, alto - 16)

        fuente_titulo = QFont("Inter", 11, QFont.Weight.Bold)
        fuente_texto = QFont("Inter", 10)
        fuente_pct = QFont("Inter", 10, QFont.Weight.Bold)

        painter.setFont(fuente_titulo)
        painter.setPen(QColor("#0f172a"))
        painter.drawText(20, 28, "Gráfica de barras")

        items = list(self.puntajes.items())
        y_inicio = 48
        alto_fila = max(36, (alto - 64) // max(1, len(items)))
        barra_x_inicio = 140
        barra_ancho_max = max(80, mitad_x - barra_x_inicio - 95)

        for idx, (clave, pts) in enumerate(items):
            y = y_inicio + idx * alto_fila
            nombre = NOMBRES_MODALIDAD.get(clave, clave)
            pct = (pts / total * 100) if total > 0 else 0.0
            color = COLORES_MODALIDAD.get(clave, QColor("#2563eb"))

            painter.setFont(fuente_texto)
            painter.setPen(QColor("#334155"))
            painter.drawText(20, y + 16, nombre)

            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor("#e2e8f0"))
            painter.drawRoundedRect(QRectF(barra_x_inicio, y + 3, barra_ancho_max, 18), 6, 6)

            ancho_barra = (pct / 100.0) * barra_ancho_max
            if ancho_barra > 0:
                painter.setBrush(color)
                painter.drawRoundedRect(QRectF(barra_x_inicio, y + 3, ancho_barra, 18), 6, 6)

            painter.setFont(fuente_pct)
            painter.setPen(QColor("#0f172a"))
            painter.drawText(int(barra_x_inicio + barra_ancho_max + 10), y + 17, f"{pct:.1f}% ({pts})")

        painter.setFont(fuente_titulo)
        painter.setPen(QColor("#0f172a"))
        painter.drawText(mitad_x + 20, 28, "Gráfica de pastel (%)")

        diametro = min(155, alto - 70)
        pastel_x = float(mitad_x + 24)
        pastel_y = float((alto - diametro) / 2 + 10)
        pastel_rect = QRectF(pastel_x, pastel_y, float(diametro), float(diametro))

        if total == 0:
            painter.setPen(QPen(QColor("#cbd5e1"), 1))
            painter.setBrush(QColor("#e2e8f0"))
            painter.drawEllipse(pastel_rect)
        else:
            angulo_actual = 90 * 16
            for clave, pts in items:
                if pts <= 0:
                    continue
                span = int(round((pts / total) * 360 * 16))
                color = COLORES_MODALIDAD.get(clave, QColor("#2563eb"))
                painter.setPen(QPen(QColor("#ffffff"), 1.5))
                painter.setBrush(color)
                painter.drawPie(pastel_rect, angulo_actual, -span)
                angulo_actual -= span

        leyenda_x = int(pastel_rect.right()) + 20
        leyenda_y = 54
        espacio_leyenda = max(36, (alto - 70) // max(1, len(items)))

        for idx, (clave, pts) in enumerate(items):
            y = leyenda_y + idx * espacio_leyenda
            pct = (pts / total * 100) if total > 0 else 0.0
            color = COLORES_MODALIDAD.get(clave, QColor("#2563eb"))

            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(color)
            painter.drawRoundedRect(QRectF(leyenda_x, y + 3, 14, 14), 3, 3)

            painter.setFont(fuente_pct)
            painter.setPen(QColor("#0f172a"))
            painter.drawText(leyenda_x + 22, y + 15, f"{pct:.1f}%")

            painter.setFont(fuente_texto)
            painter.setPen(QColor("#475569"))
            nombre = NOMBRES_MODALIDAD.get(clave, clave)
            painter.drawText(leyenda_x + 80, y + 15, nombre)

        painter.end()


class VistaResultado(QWidget):
    """Muestra las gráficas de barras/pastel, el detalle en texto y el botón reiniciar."""

    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(14)

        self.grafica = GraficaPuntajes(self)
        layout.addWidget(self.grafica)

        self.txt_resultado = QTextEdit()
        self.txt_resultado.setReadOnly(True)
        self.txt_resultado.setObjectName("txtResultado")
        layout.addWidget(self.txt_resultado, stretch=1)

        self.btn_reiniciar = QPushButton("Reiniciar")
        self.btn_reiniciar.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_reiniciar.setObjectName("btnPrimario")
        layout.addWidget(self.btn_reiniciar, alignment=Qt.AlignmentFlag.AlignCenter)

    def mostrar_resultado(self, puntajes, texto):
        self.grafica.establecer_puntajes(puntajes)
        self.txt_resultado.setHtml(_texto_a_html(texto))