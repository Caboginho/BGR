"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Widgets auxiliares reutilizaveis da interface principal do BGR.
"""

from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import QUrl, Qt, Signal
from PySide6.QtGui import QPainter, QPixmap
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QGraphicsPixmapItem,
    QGraphicsScene,
    QGraphicsTextItem,
    QGraphicsView,
    QTextBrowser,
    QVBoxLayout,
    QWidget,
)
from shiboken6 import isValid

from statblocks.i18n import SUPPORTED_LANGUAGES, translate


class SuggestionPropertyComboBox(QComboBox):
    """Combo editavel para o painel de propriedades com suporte a sugestoes contextuais."""

    value_changed = Signal(str, object)

    def __init__(self, parent: QWidget | None = None, append_mode: bool = False) -> None:
        super().__init__(parent)
        self._name = ""
        self._append_mode = append_mode
        self.setEditable(True)
        self.setInsertPolicy(QComboBox.NoInsert)
        self.setMaxVisibleItems(18)
        self.setStyleSheet("QComboBox { combobox-popup: 1; }")
        self.activated.connect(self._on_item_activated)
        line_edit = self.lineEdit()
        if line_edit is not None:
            line_edit.editingFinished.connect(self._emit_current_value)

    def get_name(self) -> str:
        """Retorna o nome da propriedade vinculada."""
        return self._name

    def set_name(self, name: str) -> None:
        """Define o nome da propriedade vinculada."""
        self._name = str(name or "")

    def get_value(self) -> str:
        """Retorna o valor textual atual."""
        return self.currentText()

    def set_value(self, value: object) -> None:
        """Atualiza o valor atual, preservando texto livre quando necessario."""
        texto = str(value or "")
        idx = self.findText(texto, Qt.MatchExactly)
        if idx >= 0:
            self.setCurrentIndex(idx)
        else:
            self.setEditText(texto)

    def set_items(self, items: list[str]) -> None:
        """Define as opcoes do combo preservando o valor atual."""
        atual = self.get_value()
        self.blockSignals(True)
        self.clear()
        self.addItems([str(item) for item in items])
        self.blockSignals(False)
        self.set_value(atual)

    def set_append_mode(self, append_mode: bool) -> None:
        """Define se itens escolhidos devem ser anexados ao texto atual."""
        self._append_mode = append_mode

    def _emit_current_value(self) -> None:
        """Emite o valor atual para o painel de propriedades."""
        self.value_changed.emit(self.get_name(), self.get_value())

    def _on_item_activated(self, index: int) -> None:
        """Aplica o item selecionado, com suporte a listas separadas por virgula."""
        if index < 0:
            return
        selecionado = self.itemText(index)
        if not self._append_mode:
            self._emit_current_value()
            return
        atual = self.get_value()
        tokens = [token.strip() for token in atual.split(",") if token.strip()]
        if selecionado and selecionado not in tokens:
            tokens.append(selecionado)
        novo_valor = ", ".join(tokens)
        self.setEditText(novo_valor)
        self._emit_current_value()


class PreviewGraphicsView(QGraphicsView):
    """View com zoom e pan para visualizacao de graficos."""

    def __init__(self) -> None:
        scene = QGraphicsScene()
        super().__init__(scene)
        self._pixmap_item = QGraphicsPixmapItem()
        self._text_item = QGraphicsTextItem()
        scene.addItem(self._pixmap_item)
        scene.addItem(self._text_item)
        self._text_item.setDefaultTextColor(Qt.darkGray)
        self._text_item.setPlainText("Preview")
        self._zoom_level = 0
        self.setRenderHints(QPainter.Antialiasing | QPainter.SmoothPixmapTransform)
        self.setDragMode(QGraphicsView.ScrollHandDrag)

    def _ensure_items(self) -> bool:
        """Garante que os itens do scene ainda existem."""
        if not isValid(self):
            return False
        scene = self.scene()
        if scene is None or not isValid(scene):
            scene = QGraphicsScene()
            self.setScene(scene)
        if not hasattr(self, "_pixmap_item") or not isValid(self._pixmap_item):
            self._pixmap_item = QGraphicsPixmapItem()
            scene.addItem(self._pixmap_item)
        if not hasattr(self, "_text_item") or not isValid(self._text_item):
            self._text_item = QGraphicsTextItem()
            self._text_item.setDefaultTextColor(Qt.darkGray)
            scene.addItem(self._text_item)
        return True

    def set_message(self, text: str) -> None:
        """Exibe um texto centralizado quando nao ha imagem."""
        if not self._ensure_items():
            return
        self._pixmap_item.setPixmap(QPixmap())
        self._text_item.setPlainText(text)
        self._text_item.setVisible(True)
        self._zoom_level = 0
        self._centralizar_texto()

    def set_pixmap(self, pixmap: QPixmap) -> None:
        """Define o pixmap exibido."""
        if not self._ensure_items():
            return
        self._pixmap_item.setPixmap(pixmap)
        self._text_item.setVisible(False)
        self._zoom_level = 0
        self.fitInView(self._pixmap_item, Qt.KeepAspectRatio)

    def wheelEvent(self, event) -> None:
        """Zoom com a roda do mouse."""
        if not self._ensure_items():
            return
        if self._pixmap_item.pixmap().isNull():
            return
        zoom_in = event.angleDelta().y() > 0
        factor = 1.25 if zoom_in else 0.8
        self._zoom_level += 1 if zoom_in else -1
        self.scale(factor, factor)

    def resizeEvent(self, event) -> None:
        """Reajusta a imagem quando a view muda de tamanho."""
        try:
            super().resizeEvent(event)
            if not self._ensure_items():
                return
            if (
                self._pixmap_item
                and self._pixmap_item.scene() is not None
                and not self._pixmap_item.pixmap().isNull()
                and self._zoom_level == 0
            ):
                self.fitInView(self._pixmap_item, Qt.KeepAspectRatio)
            if self._text_item and self._text_item.isVisible():
                self._centralizar_texto()
        except RuntimeError:
            pass

    def _centralizar_texto(self) -> None:
        """Centraliza o texto na view."""
        if not self._ensure_items():
            return
        rect = self.viewport().rect()
        text_rect = self._text_item.boundingRect()
        x = (rect.width() - text_rect.width()) / 2
        y = (rect.height() - text_rect.height()) / 2
        self._text_item.setPos(max(x, 0), max(y, 0))


class ManualWindow(QDialog):
    """Janela flutuante com o manual da aplicacao."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._language = "pt-BR"
        self.setWindowTitle("Manual da Aplicacao BGR")
        self.setWindowFlags(
            Qt.Window | Qt.WindowMinMaxButtonsHint | Qt.WindowCloseButtonHint
        )
        self.resize(800, 600)

        layout = QVBoxLayout(self)
        self._text = QTextBrowser()
        self._text.setOpenExternalLinks(True)
        layout.addWidget(self._text)

        manual_path = Path("docs") / "manual.md"
        if manual_path.exists():
            self._text.document().setBaseUrl(
                QUrl.fromLocalFile(str(manual_path.parent.resolve()) + "/")
            )
            self._text.setMarkdown(manual_path.read_text(encoding="utf-8"))
        else:
            self._text.setPlainText("Manual nao encontrado.")

    def set_language(self, language: str) -> None:
        """Atualiza idioma basico da janela de manual."""
        self._language = language if language in SUPPORTED_LANGUAGES else "pt-BR"
        self.setWindowTitle(translate(self._language, "manual_title"))
        if not (Path("docs") / "manual.md").exists():
            self._text.setPlainText(translate(self._language, "manual_not_found"))

