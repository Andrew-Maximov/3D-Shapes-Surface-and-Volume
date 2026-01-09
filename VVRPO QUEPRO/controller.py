from data_sources import TextDataSource, ConstDataSource, StringDataSource

class ObservableList:
    def __init__(self, initialValue=None):
        self.olist = initialValue
        self.callbacks = {}

    def addCallback(self, func):
        self.callbacks[func] = 1

    def delCallback(self, func):
        if func in self.callbacks:
            del self.callbacks[func]

    def _do_callbacks(self):
        for func in self.callbacks:
            func(self.olist.get_total_surface_area(), self.olist.get_total_volume())

    def get_totals(self):
        self._do_callbacks()

    def set(self, sh_list):
        self.olist = sh_list

class Controller:
    def __init__(self):
        self.sl = []
        self.model = ObservableList()

    def get_total_results_by_id(self, id, data):
        if id == 0:
            ds = TextDataSource(open(data))
        elif id == 1:
            ds = ConstDataSource(data)
        else:
            ds = StringDataSource(data)

        self.get_total_results(ds)

    def get_total_results(self, ds):
        self.sl = ds.create_shape_list()
        self.model.set(self.sl)
        self.model.get_totals()

