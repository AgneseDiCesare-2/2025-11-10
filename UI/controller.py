import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._nodo = None
        self._store = None
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model


    def handleCreaGrafo(self, e):
        self._view.txt_result.controls.clear()
        if self._store is None:
            self._view.txt_result.controls.append(ft.Text("Seleziona uno store per proseguire", color="red"))
            self._view.update_page()
            return
        if self._view._txtIntK.value is None or self._view._txtIntK.value=="":
            self._view.txt_result.controls.append(ft.Text("Inserisci k per proseguire", color="red"))
            self._view.update_page()
            return
        self._model.buildGraph(self._store.store_id, int(self._view._txtIntK.value))
        self._view.txt_result.controls.append(ft.Text("Grafo creato correttamente!"))
        self._view.txt_result.controls.append(ft.Text(f"Num nodi: {self._model.num_nodi()}"))
        self._view.txt_result.controls.append(ft.Text(f"Num archi: {self._model.num_archi()}"))

        self._view.txt_result.controls.append(ft.Text("Cinque archi con peso maggiore: "))
        magg = self._model.get_ordinati()
        for m in magg:
            self._view.txt_result.controls.append(ft.Text(f"{m[0].order_id} --> {m[1].order_id} - Peso: {m[2]}"))

        self.fillDDNodi()
        self._view._btnCerca.disabled=False
        self._view._ddNode.disabled = False

        self._view.update_page()
        return

    def handleCerca(self, e):
        if self._nodo is None:
            self._view.txt_result.controls.append(ft.Text("Seleziona uno store per proseguire"), color="red")
            self._view.update_page()
            return

        longest = self._model.get_longest_path(self._nodo.order_id)

        self._view.txt_result.controls.append(ft.Text(f"Il percorso massimo è lungo {len(longest)+1}"))
        self._view.txt_result.controls.append(ft.Text(self._nodo.order_id))
        for nodo in longest:
            self._view.txt_result.controls.append(ft.Text(nodo.order_id))

        self._view._btnRicorsione.disabled = False
        self._view.update_page()
        return

    def handleRicorsione(self, e):
        bestPath=self._model.bestPath(self._nodo)
        pass

    def fillDDStore(self):
        self._view._ddStore.options.clear()
        stores = self._model.getStores()
        for n in stores:
            self._view._ddStore.options.append(
                ft.dropdown.Option(key=n.store_name, data=n, on_click=self.getAirPartenza)
            )
        self._view.update_page()

    def getAirPartenza(self, e):
        selected_key = e.control.data
        self._store = selected_key #oggetto
        return

    def fillDDNodi(self):
        self._view._ddNode.options.clear()
        stores = self._model.getNodi()
        for n in stores:
            self._view._ddNode.options.append(
                ft.dropdown.Option(key=n.order_id, data=n, on_click=self.getNodo)
            )
        self._view.update_page()

    def getNodo(self, e):
        selected_key = e.control.data
        self._nodo = selected_key #oggetto
        return