# -*- coding: utf-8 -*-
"""
Estilos visuales (QSS) en tonos azules, blancos y grises para PyQt6.
"""

ESTILO_APLICACION = """
QWidget {
    background-color: #f4f6f9;
    color: #1e293b;
    font-family: "Inter", "Segoe UI", "Roboto", Arial, sans-serif;
    font-size: 14px;
}
QFrame#tarjeta {
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 12px;
}
#lblTituloApp {
    color: #0f172a;
    font-size: 22px;
    font-weight: 700;
}
#lblSubtituloApp {
    color: #64748b;
    font-size: 13px;
}
#lblProgreso {
    color: #334155;
    font-size: 13px;
    font-weight: 600;
}
#lblPregunta {
    font-size: 18px;
    font-weight: 700;
    color: #0f172a;
    padding: 4px 0;
}
#lblInstrucciones {
    color: #64748b;
    font-size: 12px;
}
QProgressBar {
    background-color: #e2e8f0;
    border: none;
    border-radius: 6px;
}
QProgressBar::chunk {
    background-color: #1d4ed8;
    border-radius: 6px;
}
QRadioButton {
    background-color: #ffffff;
    color: #1e293b;
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    padding: 11px 16px;
}
QRadioButton:hover {
    border-color: #2563eb;
    background-color: #eff6ff;
}
QRadioButton:checked {
    border: 2px solid #1d4ed8;
    background-color: #dbeafe;
    color: #0f172a;
    font-weight: 600;
}
QPushButton {
    background-color: #e2e8f0;
    color: #334155;
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    padding: 10px 22px;
    font-weight: 600;
}
QPushButton:hover {
    background-color: #cbd5e1;
    color: #0f172a;
}
QPushButton:disabled {
    background-color: #f1f5f9;
    color: #94a3b8;
    border-color: #e2e8f0;
}
#btnPrimario {
    background-color: #1d4ed8;
    color: #ffffff;
    border: none;
}
#btnPrimario:hover {
    background-color: #1e40af;
}
#txtResultado {
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 10px;
    padding: 16px 20px;
    color: #1e293b;
}
"""