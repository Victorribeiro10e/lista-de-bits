import tkinter as tk
from tkinter import ttk

class VisualizadorBits:
    def __init__(self):
        self.janela = tk.Tk()
        self.janela.title("Visualizador de Bits")
        self.janela.geometry("500x300")
        
        self.criar_widgets()
    
    def criar_widgets(self):
        # Entrada de número
        tk.Label(self.janela, text="Digite um número (0-255):").pack(pady=10)
        
        self.entrada = tk.Entry(self.janela, width=20)
        self.entrada.pack()
        
        # Botão para visualizar
        tk.Button(self.janela, text="Visualizar Bits", 
                 command=self.mostrar_bits).pack(pady=10)
        
        # Frame para mostrar bits
        self.frame_bits = tk.Frame(self.janela)
        self.frame_bits.pack(pady=20)
        
        # Labels para bits (serão criados dinamicamente)
        self.labels_bits = []
    
    def mostrar_bits(self):
        try:
            numero = int(self.entrada.get())
            if 0 <= numero <= 255:
                # Limpa labels anteriores
                for label in self.labels_bits:
                    label.destroy()
                self.labels_bits.clear()
                
                # Converte para binário
                binario = bin(numero)[2:].zfill(8)
                
                # Cria labels para cada bit
                for i, bit in enumerate(binario):
                    frame_bit = tk.Frame(self.frame_bits, relief=tk.RAISED, 
                                       borderwidth=2)
                    frame_bit.grid(row=0, column=i, padx=2)
                    
                    # Valor posicional (potência de 2)
                    tk.Label(frame_bit, text=f"2^{7-i}").pack()
                    
                    # Bit (0 ou 1) com cor
                    cor = "red" if bit == "1" else "blue"
                    label_bit = tk.Label(frame_bit, text=bit, 
                                       font=("Arial", 16, "bold"),
                                       fg=cor, width=3)
                    label_bit.pack()
                    self.labels_bits.append(frame_bit)
                
                # Mostra resultado
                tk.Label(self.janela, 
                        text=f"Decimal: {numero} | Binário: {binario}",
                        font=("Arial", 12)).pack(pady=10)
            else:
                tk.messagebox.showerror("Erro", "Digite um número entre 0 e 255")
        except ValueError:
            tk.messagebox.showerror("Erro", "Digite um número válido")
    
    def executar(self):
        self.janela.mainloop()

# Para executar:
# app = VisualizadorBits()
# app.executar()