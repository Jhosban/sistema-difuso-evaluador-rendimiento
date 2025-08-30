# """Evaluación del rendimiento de un jugador de fútbol con lógica difusa y GUI con inputs"""

# import numpy as np
# import skfuzzy as fuzz
# from skfuzzy import control as ctrl
# import matplotlib.pyplot as plt
# from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
# import tkinter as tk
# from tkinter import ttk, messagebox

# # ======================
# # Definición de variables
# # ======================
# velocidad = ctrl.Antecedent(np.arange(0, 11, 1), 'velocidad')
# pase = ctrl.Antecedent(np.arange(0, 11, 1), 'pase')
# resistencia = ctrl.Antecedent(np.arange(0, 11, 1), 'resistencia')
# rendimiento = ctrl.Consequent(np.arange(0, 11, 1), 'rendimiento')

# # ======================
# # Conjuntos difusos
# # ======================
# velocidad['baja'] = fuzz.trapmf(velocidad.universe, [0, 0, 2, 4])
# velocidad['media'] = fuzz.trimf(velocidad.universe, [3, 5, 7])
# velocidad['alta'] = fuzz.trapmf(velocidad.universe, [6, 8, 10, 10])

# pase['malo'] = fuzz.trapmf(pase.universe, [0, 0, 3, 4])
# pase['normal'] = fuzz.trimf(pase.universe, [3, 5, 7])
# pase['bueno'] = fuzz.trapmf(pase.universe, [6, 8, 10, 10])

# resistencia['baja'] = fuzz.trapmf(resistencia.universe, [0, 0, 2, 4])
# resistencia['media'] = fuzz.trimf(resistencia.universe, [3, 5, 7])
# resistencia['alta'] = fuzz.trapmf(resistencia.universe, [6, 8, 10, 10])

# rendimiento['bajo'] = fuzz.trimf(rendimiento.universe, [0, 0, 4])
# rendimiento['medio'] = fuzz.trimf(rendimiento.universe, [3, 5, 7])
# rendimiento['alto'] = fuzz.trimf(rendimiento.universe, [6, 10, 10])

# # ======================
# # Reglas difusas
# # ======================
# rule1 = ctrl.Rule(velocidad['alta'] & pase['bueno'] & resistencia['alta'], rendimiento['alto'])
# rule2 = ctrl.Rule(velocidad['media'] & pase['normal'] & resistencia['media'], rendimiento['medio'])
# rule3 = ctrl.Rule(velocidad['baja'] & pase['malo'], rendimiento['bajo'])
# rule4 = ctrl.Rule(pase['bueno'] & resistencia['alta'], rendimiento['alto'])
# rule5 = ctrl.Rule(velocidad['alta'] & resistencia['baja'], rendimiento['medio'])

# rendimiento_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5])
# simulador = ctrl.ControlSystemSimulation(rendimiento_ctrl)

# # ======================
# # Interfaz gráfica
# # ======================
# class FuzzyApp(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Evaluador de Rendimiento")
#         self.geometry("700x500")

#         # Inputs
#         self.lbl_vel = ttk.Label(self, text="Velocidad (0-10):")
#         self.lbl_vel.pack()
#         self.entry_vel = ttk.Entry(self)
#         self.entry_vel.pack()

#         self.lbl_pas = ttk.Label(self, text="Precisión de pase (0-10):")
#         self.lbl_pas.pack()
#         self.entry_pas = ttk.Entry(self)
#         self.entry_pas.pack()

#         self.lbl_res = ttk.Label(self, text="Resistencia (0-10):")
#         self.lbl_res.pack()
#         self.entry_res = ttk.Entry(self)
#         self.entry_res.pack()

#         # Botón calcular
#         btn = ttk.Button(self, text="Calcular rendimiento", command=self.calcular)
#         btn.pack(pady=10)

#         # Resultado
#         self.resultado_lbl = ttk.Label(self, text="Resultado: ", font=("Arial", 12))
#         self.resultado_lbl.pack(pady=10)

#         # Gráfico matplotlib
#         self.fig, self.ax = plt.subplots(figsize=(5,3))
#         self.canvas = FigureCanvasTkAgg(self.fig, master=self)
#         self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

#     def calcular(self):
#         try:
#             valorVel = float(self.entry_vel.get())
#             valorPas = float(self.entry_pas.get())
#             valorRes = float(self.entry_res.get())

#             if not (0 <= valorVel <= 10 and 0 <= valorPas <= 10 and 0 <= valorRes <= 10):
#                 messagebox.showerror("Error", "Todos los valores deben estar entre 0 y 10")
#                 return

#             simulador.input['velocidad'] = valorVel
#             simulador.input['pase'] = valorPas
#             simulador.input['resistencia'] = valorRes
#             simulador.compute()

#             resultado = simulador.output['rendimiento']
#             if resultado < 4:
#                 rend_str = "Bajo"
#             elif resultado < 7:
#                 rend_str = "Medio"
#             else:
#                 rend_str = "Alto"

#             self.resultado_lbl.config(text=f"Rendimiento: {rend_str} ({resultado:.2f})")

#             self.ax.clear()
#             rendimiento.view(sim=simulador, ax=self.ax)
#             self.canvas.draw()

#         except ValueError:
#             messagebox.showerror("Error", "Ingrese valores numéricos válidos")

# # ======================
# # Ejecutar aplicación
# # ======================
# if __name__ == "__main__":
#     app = FuzzyApp()
#     app.mainloop()

import numpy as np
import matplotlib.pyplot as plt
import skfuzzy as fuzz

# Crear la figura con 3 subgráficos
plt.figure(figsize=(15, 10))

# Configurar el rango de valores de 0 a 10
x = np.arange(0, 11, 0.1)

# Gráfico de Velocidad
plt.subplot(3, 1, 1)
plt.title('Conjuntos Difusos - Velocidad')
vel_baja = fuzz.trapmf(x, [0, 0, 2, 4])
vel_media = fuzz.trimf(x, [3, 5, 7])
vel_alta = fuzz.trapmf(x, [6, 8, 10, 10])
plt.plot(x, vel_baja, 'b', linewidth=1.5, label='Baja')
plt.plot(x, vel_media, 'g', linewidth=1.5, label='Media')
plt.plot(x, vel_alta, 'r', linewidth=1.5, label='Alta')
plt.legend()
plt.grid(True)

# Gráfico de Pase
plt.subplot(3, 1, 2)
plt.title('Conjuntos Difusos - Pase')
pas_malo = fuzz.trapmf(x, [0, 0, 3, 4])
pas_normal = fuzz.trimf(x, [3, 5, 7])
pas_bueno = fuzz.trapmf(x, [6, 8, 10, 10])
plt.plot(x, pas_malo, 'b', linewidth=1.5, label='Malo')
plt.plot(x, pas_normal, 'g', linewidth=1.5, label='Normal')
plt.plot(x, pas_bueno, 'r', linewidth=1.5, label='Bueno')
plt.legend()
plt.grid(True)

# Gráfico de Resistencia
plt.subplot(3, 1, 3)
plt.title('Conjuntos Difusos - Resistencia')
res_baja = fuzz.trapmf(x, [0, 0, 2, 4])
res_media = fuzz.trimf(x, [3, 5, 7])
res_alta = fuzz.trapmf(x, [6, 8, 10, 10])
plt.plot(x, res_baja, 'b', linewidth=1.5, label='Baja')
plt.plot(x, res_media, 'g', linewidth=1.5, label='Media')
plt.plot(x, res_alta, 'r', linewidth=1.5, label='Alta')
plt.legend()
plt.grid(True)

# Ajustar el espaciado entre subgráficos
plt.tight_layout()
plt.show()
