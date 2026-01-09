class SummaCalculator:
    def __init__(self):
        self.total_surface_area = 0.0
        self.total_volume = 0.0
        self.sum_enabled = True

    def add_values(self, surface_area, volume):
        if self.sum_enabled:
            self.total_surface_area += surface_area
            self.total_volume += volume

    def reset_values(self):
        self.total_surface_area = 0.0
        self.total_volume = 0.0

    def set_sum_enabled(self, enabled):
        self.sum_enabled = enabled

    def get_total_surface_area(self):
        return self.total_surface_area

    def get_total_volume(self):
        return self.total_volume

class SummaDisplayer:
    def __init__(self, label_surface_area, label_volume, summa_calculator):
        self.label_surface_area = label_surface_area
        self.label_volume = label_volume
        self.summa_calculator = summa_calculator

    def update_labels(self):
        self.label_surface_area.configure(text=f'{self.summa_calculator.get_total_surface_area():.2f}')
        self.label_volume.configure(text=f'{self.summa_calculator.get_total_volume():.2f}')

class OnSummaEnabledChange:
    def __init__(self, summa_calculator):
        self.summa_calculator = summa_calculator

    def __call__(self, *args):
        self.summa_calculator.set_sum_enabled(not self.summa_calculator.sum_enabled)