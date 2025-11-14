import tkinter as tk

class CalculadoraIMC:
    def __init__(self, peso: str, altura: str):
        self.peso = float(peso)
        self.altura = float(altura)
        self.imc = self.calcula_imc()

    def calcula_imc(self) -> float:
        return self.peso / (self.altura ** 2)

    def valida_imc(self) -> str:
        if self.imc < 18.5:
            return f"Abaixo do peso • IMC {self.imc:.2f}"
        elif 18.5 <= self.imc < 25:
            return f"Peso normal • IMC {self.imc:.2f}"
        else:
            return f"Acima do peso • IMC {self.imc:.2f}"


# ---------------- INTERFACE ---------------- #

janela = tk.Tk()
janela.title("Calculadora de IMC")
janela.geometry("300x400")

# Nome
tk.Label(janela, text="Nome do paciente:").pack(pady=5)
entry_nome = tk.Entry(janela)
entry_nome.pack(pady=5)

# Endereço
tk.Label(janela, text="Endereço completo:").pack(pady=5)
entry_endereco = tk.Entry(janela)
entry_endereco.pack(pady=5)

# Peso
tk.Label(janela, text="Digite seu peso (kg):").pack(pady=5)
entry_peso = tk.Entry(janela)
entry_peso.pack(pady=5)

# Altura
tk.Label(janela, text="Digite sua altura (m):").pack(pady=5)
entry_altura = tk.Entry(janela)
entry_altura.pack(pady=5)

# Onde vai aparecer o resultado
resultado = tk.Label(janela, text="")
resultado.pack(pady=10)


def calcular():
    nome = entry_nome.get()
    end = entry_endereco.get()
    peso = entry_peso.get()
    altura = entry_altura.get()

    try:
        imc_obj = CalculadoraIMC(peso, altura)
        resultado.config(text=f"{nome}\n{end}\n{imc_obj.valida_imc()}")
    except:
        resultado.config(text="Erro: valores inválidos.")


def reniciar():
    entry_nome.delete(0, tk.END)
    entry_endereco.delete(0, tk.END)
    entry_peso.delete(0, tk.END)
    entry_altura.delete(0, tk.END)
    resultado.config(text="")


def sair():
    janela.destroy()


# Botões
tk.Button(janela, text="Calcular", command=calcular).pack(pady=5)
tk.Button(janela, text="Reniciar", command=reniciar).pack(pady=5)
tk.Button(janela, text="Sair", command=sair).pack(pady=5)

janela.mainloop()
