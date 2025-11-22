import tkinter as tk
from tkinter import ttk, messagebox
import math

class CalculadoraCircuitoMixto:
    def __init__(self, root):
        self.root = root
        root.title("Calculadora de Circuito Mixto")
        root.geometry("850x650") # Tamaño de la ventana

        # Variables de entrada
        self.v_in = tk.DoubleVar()
        self.r1 = tk.DoubleVar()
        self.r2 = tk.DoubleVar()
        self.r3 = tk.DoubleVar()
        self.r4 = tk.DoubleVar()

        # Configuración del Grid principal
        self.root.columnconfigure(0, weight=1) # Entrada
        self.root.columnconfigure(1, weight=2) # Visualización/Resultados
        self.root.rowconfigure(0, weight=1)

        # Crear y posicionar los paneles
        self.crear_panel_entrada()
        self.crear_panel_resultados()
        
        # Inicializar con valores por defecto
        self.v_in.set(12.0)
        self.r1.set(1000)
        self.r2.set(1500)
        self.r3.set(1500)
        self.r4.set(500)
        
        # Ejecutar el cálculo inicial
        self.calcular_circuito()

    # --- 1. Panel de Entrada de Parámetros ---
    def crear_panel_entrada(self):
        frame_entrada = ttk.LabelFrame(self.root, text="⚡ Entrada de Parámetros (Ohms y Volts)")
        frame_entrada.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        frame_entrada.columnconfigure(1, weight=1) # Para expandir la columna de entradas

        # Diccionario de entradas para simplificar la creación
        inputs = [
            ("Voltaje de la Fuente (V)", self.v_in),
            ("Resistencia R1 (Ω)", self.r1),
            ("Resistencia R2 (Ω)", self.r2),
            ("Resistencia R3 (Ω)", self.r3),
            ("Resistencia R4 (Ω)", self.r4)
        ]

        # Crear las etiquetas y campos de entrada
        for i, (label_text, var) in enumerate(inputs):
            label = ttk.Label(frame_entrada, text=label_text)
            label.grid(row=i, column=0, padx=5, pady=5, sticky="w")
            
            entry = ttk.Entry(frame_entrada, textvariable=var, width=12)
            entry.grid(row=i, column=1, padx=5, pady=5, sticky="ew")
            
        # Botones de Acción
        btn_calcular = ttk.Button(frame_entrada, text="Calcular", command=self.calcular_circuito)
        btn_calcular.grid(row=len(inputs), column=0, columnspan=2, padx=5, pady=10, sticky="ew")

        btn_reset = ttk.Button(frame_entrada, text="Restablecer Valores", command=self.reset_valores)
        btn_reset.grid(row=len(inputs) + 1, column=0, columnspan=2, padx=5, pady=5, sticky="ew")

    # --- 2. Panel de Visualización y Resultados ---
    def crear_panel_resultados(self):
        self.frame_resultados = ttk.Frame(self.root)
        self.frame_resultados.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        self.frame_resultados.rowconfigure(1, weight=1)

        # Título
        ttk.Label(self.frame_resultados, text="🔍 Esquema del Circuito y Resultados", 
                  font=("Arial", 12, "bold")).pack(pady=5)
        
        # --- Área para el Diagrama del Circuito (Simulado) ---
        # En una aplicación real, se usaría un Canvas o una imagen
        ttk.Label(self.frame_resultados, text="[Diagrama del Circuito Mixto R1, R2//R3, R4]", 
                  foreground="gray").pack(pady=5)
        # Etiqueta para el diagrama. Una imagen real del circuito (Figura 1) iría aquí.
        # 

        # --- Área de Resultados Tabulares ---
        self.notebook = ttk.Notebook(self.frame_resultados)
        self.notebook.pack(padx=5, pady=10, fill="both", expand=True)

        # Pestaña 1: Parámetros Globales
        self.tab_global = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_global, text="Parámetros Globales")
        self.tree_global = self.crear_tabla_global(self.tab_global)

        # Pestaña 2: Valores por Componente
        self.tab_componentes = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_componentes, text="Valores por Componente")
        self.tree_componentes = self.crear_tabla_componentes(self.tab_componentes)
        
    def crear_tabla_global(self, parent):
        tree = ttk.Treeview(parent, columns=('Valor', 'Unidad'), show='headings')
        tree.heading('Valor', text='Valor')
        tree.heading('Unidad', text='Unidad')
        tree.column('Valor', anchor='center', width=120)
        tree.column('Unidad', anchor='center', width=80)
        
        tree.pack(fill='both', expand=True)
        return tree

    def crear_tabla_componentes(self, parent):
        tree = ttk.Treeview(parent, columns=('Voltaje', 'Corriente', 'Resistencia'), show='headings')
        tree.heading('Voltaje', text='V (Volts)')
        tree.heading('Corriente', text='I (Amps)')
        tree.heading('Resistencia', text='R (Ohms)')
        tree.column('Voltaje', anchor='center', width=120)
        tree.column('Corriente', anchor='center', width=120)
        tree.column('Resistencia', anchor='center', width=120)
        
        tree.pack(fill='both', expand=True)
        return tree

    # --- 3. Lógica de Cálculo ---
    def calcular_circuito(self):
        try:
            # 1. Obtener valores de entrada y validar
            V_in = self.v_in.get()
            R1 = self.r1.get()
            R2 = self.r2.get()
            R3 = self.r3.get()
            R4 = self.r4.get()

            if any(r <= 0 for r in [R1, R2, R3, R4]):
                raise ValueError("Todas las resistencias deben ser positivas.")
            
            # 2. CALCULAR RESISTENCIA EQUIVALENTE (Req)
            # El circuito es: R1 en serie con (R2 en paralelo con R3) en serie con R4
            
            # R_paralelo = R2 || R3
            R_paralelo = (R2 * R3) / (R2 + R3)
            
            # R_eq = R1 + R_paralelo + R4 (Serie)
            R_eq = R1 + R_paralelo + R4
            
            # 3. CALCULAR CORRIENTE TOTAL (I1)
            # I1 = V_in / R_eq (Ley de Ohm)
            I1 = V_in / R_eq

            # 4. CALCULAR VOLTAJES DE SERIE (V1 y V4) y CORRIENTES (I_R1, I_R4)
            
            # La corriente total I1 pasa por R1 y R4.
            I_R1 = I1
            I_R4 = I1
            
            V1 = I_R1 * R1
            V4 = I_R4 * R4
            
            # 5. CALCULAR VOLTAJE EN LA RAMA PARALELO (V_paralelo)
            # V_paralelo = V_in - V1 - V4 (Ley de Voltajes de Kirchhoff)
            V_paralelo = V_in - V1 - V4
            
            # V2 = V3 = V_paralelo
            V2 = V_paralelo
            V3 = V_paralelo
            
            # 6. CALCULAR CORRIENTES EN LA RAMA PARALELO (I_R2, I_R3)
            # I = V / R (Ley de Ohm)
            I_R2 = V2 / R2
            I_R3 = V3 / R3
            
            # Corriente I2 es la suma de las corrientes en el paralelo, que es la corriente que entra al paralelo (I_paralelo)
            # Por la Ley de Corrientes de Kirchhoff, I2 = I_R2 + I_R3
            I2 = I_R2 + I_R3
            
            # Verificar si I1 y I2 son iguales (deberían serlo en un cálculo ideal)
            # Si el cálculo es correcto, I1 == I2 (o muy similar debido a errores de punto flotante)

            # 7. ACTUALIZAR RESULTADOS
            self.mostrar_resultados(R_eq, I1, V1, V2, V3, V4, I_R1, I_R2, I_R3, I_R4, I2, V_in, R1, R2, R3, R4)

        except ValueError as e:
            messagebox.showerror("Error de Entrada", f"Datos no válidos: {e}")
        except ZeroDivisionError:
            messagebox.showerror("Error de Cálculo", "División por cero. Asegúrese de que las resistencias sean positivas y distintas de cero.")
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error inesperado: {e}")

    # --- 4. Presentación de Resultados ---
    def mostrar_resultados(self, R_eq, I1, V1, V2, V3, V4, I_R1, I_R2, I_R3, I_R4, I2, V_in, R1, R2, R3, R4):
        # Limpiar Tablas
        for item in self.tree_global.get_children():
            self.tree_global.delete(item)
        for item in self.tree_componentes.get_children():
            self.tree_componentes.delete(item)

        # --- Pestaña Global ---
        self.tree_global.insert('', tk.END, text='Req', values=('R. Equivalente', f"{R_eq:.4f}", 'Ω'))
        self.tree_global.insert('', tk.END, text='I1', values=('Corriente Total (I1)', f"{I1:.4f}", 'A'))
        self.tree_global.insert('', tk.END, text='I2', values=('Corriente de Rama (I2)', f"{I2:.4f}", 'A'))

        # --- Pestaña Componentes ---
        
        # Formatear valores para la tabla
        def f(val):
            return f"{val:.4f}"

        # Insertar valores de la Fuente (V_in)
        self.tree_componentes.insert('', tk.END, text='Fuente', values=(f(V_in), f(I1), '-'), tags=('bold',))
        
        # Insertar valores de R1
        self.tree_componentes.insert('', tk.END, text='R1', values=(f(V1), f(I_R1), f(R1)))
        
        # Insertar valores de R2
        self.tree_componentes.insert('', tk.END, text='R2', values=(f(V2), f(I_R2), f(R2)))
        
        # Insertar valores de R3
        self.tree_componentes.insert('', tk.END, text='R3', values=(f(V3), f(I_R3), f(R3)))
        
        # Insertar valores de R4
        self.tree_componentes.insert('', tk.END, text='R4', values=(f(V4), f(I_R4), f(R4)))
        
        # Aplicar estilo de negrita al primer elemento
        self.tree_componentes.tag_configure('bold', font=('Arial', 10, 'bold'))
        
        # Mensaje de confirmación opcional
        self.root.title("Calculadora de Circuito Mixto - ¡Cálculo Exitoso!")
        
    def reset_valores(self):
        # Restablecer las variables a cero o a un valor base
        self.v_in.set(0.0)
        self.r1.set(0.0)
        self.r2.set(0.0)
        self.r3.set(0.0)
        self.r4.set(0.0)
        
        # Limpiar tablas
        for item in self.tree_global.get_children():
            self.tree_global.delete(item)
        for item in self.tree_componentes.get_children():
            self.tree_componentes.delete(item)
        
        self.root.title("Calculadora de Circuito Mixto - Valores Restablecidos")


if __name__ == "__main__":
    root = tk.Tk()
    app = CalculadoraCircuitoMixto(root)
    root.mainloop()