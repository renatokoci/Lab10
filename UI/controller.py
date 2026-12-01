import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        try:
            soglia = float(self._view.importo_medio_minimo.value)
            if soglia < 0:
                self._view.show_alert("Valore negativo")
                return
        except ValueError:
            self._view.show_alert("Inserire valore corretto!")
            return

        self._model.costruisci_grafo(soglia)
        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(ft.Text(f"tot nodi: {self._model.get_num_nodes()}, tot archi: {self._model.get_num_edges()}"))
        for u, v, data in self._model.get_all_edges():
            self._view.lista_visualizzazione.controls.append(ft.Text(f"{u} - {v}: {data['weight']:.2F} €"))

        self._view.update()

