from collections import Counter
import tkinter as tk

ARQUIVO_SAIDA = r"C:\Users\Elain\OneDrive\Área de Trabalho\COLETOR\resultado.txt"

def gerar():
    conteudo = texto.get("1.0", tk.END)

    codigos = [
        linha.strip()
        for linha in conteudo.splitlines()
        if linha.strip()
    ]

    contagem = Counter(codigos)

    with open(ARQUIVO_SAIDA, "w", encoding="utf-8") as arquivo:
        for codigo, qtd in sorted(contagem.items()):
            arquivo.write(f"{codigo};{qtd}\n")

    status.config(text="Arquivo gerado com sucesso!")

janela = tk.Tk()
janela.title("Coletor de Dados")
janela.geometry("700x500")

texto = tk.Text(janela)
texto.pack(fill="both", expand=True, padx=10, pady=10)

btn = tk.Button(
    janela,
    text="Gerar Arquivo",
    command=gerar
)

btn.pack(pady=10)

status = tk.Label(janela, text="")
status.pack()

janela.mainloop()