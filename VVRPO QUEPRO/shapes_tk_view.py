from tkinter_facade import TkinterFacade
from controller import Controller
from load import TotalsDisplayer, FileLoader, DefaultLoader, StringLoader
from Summa import SummaCalculator, SummaDisplayer, OnSummaEnabledChange

window = TkinterFacade.create_window('Посчитать площадь поверхности и объём фигур', '500x400')

# Фрейм для ввода значений
input_frame = TkinterFacade.create_frame(window)
TkinterFacade.pack(input_frame, pady=10)

# Поля для ввода значений
lb_a = TkinterFacade.create_label(input_frame, text='Длина:')
TkinterFacade.grid(lb_a, column=0, row=0, padx=5, pady=5)
en_a = TkinterFacade.create_entry(input_frame, width=10)
TkinterFacade.grid(en_a, column=1, row=0, padx=5, pady=5)

lb_b = TkinterFacade.create_label(input_frame, text='Ширина:')
TkinterFacade.grid(lb_b, column=2, row=0, padx=5, pady=5)
en_b = TkinterFacade.create_entry(input_frame, width=10)
TkinterFacade.grid(en_b, column=3, row=0, padx=5, pady=5)

lb_c = TkinterFacade.create_label(input_frame, text='Высота:')
TkinterFacade.grid(lb_c, column=4, row=0, padx=5, pady=5)
en_c = TkinterFacade.create_entry(input_frame, width=10)
TkinterFacade.grid(en_c, column=5, row=0, padx=5, pady=5)

# Переключатели для выбора типа фигуры
shape_type = TkinterFacade.create_int_var(value=1)

rb_parallelepiped = TkinterFacade.create_radiobutton(input_frame, text='Параллелепипед', variable=shape_type, value=1)
TkinterFacade.grid(rb_parallelepiped, column=0, row=1, columnspan=3, padx=5, pady=5)

rb_prism = TkinterFacade.create_radiobutton(input_frame, text='Призма', variable=shape_type, value=2)
TkinterFacade.grid(rb_prism, column=3, row=1, columnspan=3, padx=5, pady=5)

# Флажок для создания файла
create_file_var = TkinterFacade.create_boolean_var(value=False)
cb_create_file = TkinterFacade.create_checkbutton(input_frame, text='Создать файл', variable=create_file_var)
TkinterFacade.grid(cb_create_file, column=0, row=2, columnspan=6, padx=5, pady=5)

# Фрейм для кнопок
button_frame = TkinterFacade.create_frame(window)
TkinterFacade.pack(button_frame, pady=10)

# Фрейм для отображения результатов
lb_frame = TkinterFacade.create_frame(window)
TkinterFacade.pack(lb_frame, pady=10)

lb_surface_area = TkinterFacade.create_label(lb_frame, text='0')
TkinterFacade.grid(lb_surface_area, column=1, row=0)

lb_volume = TkinterFacade.create_label(lb_frame, text='0')
TkinterFacade.grid(lb_volume, column=1, row=1)

lb1 = TkinterFacade.create_label(lb_frame, text='Общая площадь поверхности:')
TkinterFacade.grid(lb1, column=0, row=0)

lb2 = TkinterFacade.create_label(lb_frame, text='Общий объём:')
TkinterFacade.grid(lb2, column=0, row=1)

# Создание объектов для суммирования
summa_calculator = SummaCalculator()

summa_surface_area_label = TkinterFacade.create_label(lb_frame, text='0')
TkinterFacade.grid(summa_surface_area_label, column=1, row=3)

summa_volume_label = TkinterFacade.create_label(lb_frame, text='0')
TkinterFacade.grid(summa_volume_label, column=1, row=4)

summa_surface_area_text = TkinterFacade.create_label(lb_frame, text='Суммарная площадь поверхности:')
TkinterFacade.grid(summa_surface_area_text, column=0, row=3)

summa_volume_text = TkinterFacade.create_label(lb_frame, text='Суммарный объём:')
TkinterFacade.grid(summa_volume_text, column=0, row=4)

summa_displayer = SummaDisplayer(summa_surface_area_label, summa_volume_label, summa_calculator)

# Переключатель для суммирования
summa_enabled_var = TkinterFacade.create_boolean_var(value=True)
cb_summa_enabled = TkinterFacade.create_checkbutton(lb_frame, text='Суммировать', variable=summa_enabled_var)
TkinterFacade.grid(cb_summa_enabled, column=2, row=2)

# Привязываем изменение состояния флажка к функции
on_summa_enabled_change = OnSummaEnabledChange(summa_calculator)
summa_enabled_var.trace_add("write", on_summa_enabled_change)

# Кнопка для обнуления сумм
reset_button = TkinterFacade.create_button(lb_frame, text='Обнулить суммы',
                                             command=lambda: [summa_calculator.reset_values(), summa_displayer.update_labels()])
TkinterFacade.grid(reset_button, column=3, row=2)

ctrl = Controller()

totals_displayer = TotalsDisplayer(lb_surface_area, lb_volume)
ctrl.model.addCallback(lambda sa, vol: [
    totals_displayer.show_totals(sa, vol),
    summa_calculator.add_values(sa, vol) if summa_enabled_var.get() else None,
    summa_displayer.update_labels()
])

file_loader = FileLoader(ctrl, lb_surface_area, lb_volume)
default_loader = DefaultLoader(ctrl, lb_surface_area, lb_volume)
string_loader = StringLoader(ctrl, lb_surface_area, lb_volume, create_file_var)

b1 = TkinterFacade.create_button(button_frame, text='Считать',
            command=lambda: string_loader.load_from_string(
                a=en_a.get(), b=en_b.get(), c=en_c.get(), shape_type=shape_type.get()))
TkinterFacade.grid(b1, column=0, row=0, padx=5, pady=5)

b2 = TkinterFacade.create_button(button_frame, text='По умолчанию', command=default_loader.load_default)
TkinterFacade.grid(b2, column=1, row=0, padx=5, pady=5)

b3 = TkinterFacade.create_button(button_frame, text='Открыть файл', command=lambda: file_loader.load_from_file(TkinterFacade.ask_open_filename()))
TkinterFacade.grid(b3, column=2, row=0, padx=5, pady=5)

window.mainloop()