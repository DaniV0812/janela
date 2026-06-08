import tkinter as tk
from tkinter import ttk
from conta import Conta
import json 
import tkinter as tk
from tkinter import ttk, messagebox
from conta import Conta
import json

def cadastrar():
    titular = entry_titular.get().strip()
    agencia = entry_agencia.get().strip()
    cpf = entry_cpf.get().strip()

    if not titular or not agencia or not cpf:
        messagebox.showerror("Erro", "Preencha todos os campos!")
        return

    try:
        conta = Conta(titular, agencia, cpf)
        
        with open("clientes.json", "r") as arquivo:
            clientes = json.load(arquivo)
        
        clientes.append({
            "titular": conta.titular,
            "agencia": conta.agencia,
            "numero": conta.numero,
            "cpf": conta.cpf,
            "saldo": conta.saldo,
            "senha": conta.senha,
            "chavepix": conta.chavepix
        })
        
        with open("clientes.json", "w") as arquivo:
            json.dump(clientes, arquivo, indent=4)
        
        messagebox.showinfo("Sucesso", f"Conta cadastrada com sucesso!\nNúmero da conta: {conta.numero}")
        
        # Limpar campos
        entry_titular.delete(0, tk.END)
        entry_agencia.delete(0, tk.END)
        entry_cpf.delete(0, tk.END)
        
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao cadastrar: {e}")

def abrir_janela_login():
    # (Mesma função da versão anterior - mantida)
    login_win = tk.Toplevel()
    login_win.title("Login")
    login_win.geometry("380x280")
    login_win.configure(bg="#1e1e1e")
    
    tk.Label(login_win, text="🔑 Login no Sistema", font=("Arial", 16, "bold"), 
             bg="#1e1e1e", fg="#00bfff").pack(pady=20)
    
    tk.Label(login_win, text="CPF:", bg="#1e1e1e", fg="white").pack(anchor="w", padx=50)
    entry_cpf_l = tk.Entry(login_win, font=("Arial", 11))
    entry_cpf_l.pack(pady=5, padx=50, fill="x")
    
    tk.Label(login_win, text="Senha:", bg="#1e1e1e", fg="white").pack(anchor="w", padx=50)
    entry_senha_l = tk.Entry(login_win, font=("Arial", 11), show="*")
    entry_senha_l.pack(pady=5, padx=50, fill="x")
    
    ttk.Button(login_win, text="Entrar", command=lambda: messagebox.showinfo("Login", "Login simulado")).pack(pady=20)

# ==================== Janela Principal - Estilo Moderno ====================
janela = tk.Tk()
janela.title("Banco Digital - Cadastro")
janela.geometry("460x480")
janela.resizable(False, False)
janela.configure(bg="#1e1e1e")  # Fundo escuro

# Estilo
style = ttk.Style()
style.theme_use('clam')

style.configure("TLabel", background="#1e1e1e", foreground="#ffffff")
style.configure("TButton", font=("Arial", 10, "bold"), padding=8)
style.configure("Accent.TButton", background="#00bfff", foreground="black")

# Título
titulo = tk.Label(janela, text="🛡️ Banco Digital", font=("Arial", 20, "bold"), 
                  fg="#00bfff", bg="#1e1e1e")
titulo.pack(pady=20)

tk.Label(janela, text="Cadastro de Nova Conta", font=("Arial", 14), 
         fg="#a0a0a0", bg="#1e1e1e").pack(pady=(0,20))

# Frame central
frame = tk.Frame(janela, bg="#2d2d2d", padx=40, pady=30, relief="flat")
frame.pack(padx=30, pady=10, fill="both", expand=True)

# Campos
tk.Label(frame, text="Nome do Titular", bg="#2d2d2d", fg="#ffffff", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=5)
entry_titular = tk.Entry(frame, font=("Arial", 11), width=35, bg="#3d3d3d", fg="white", insertbackground="white", relief="flat", bd=1)
entry_titular.grid(row=1, column=0, pady=5)

tk.Label(frame, text="Agência", bg="#2d2d2d", fg="#ffffff", font=("Arial", 10)).grid(row=2, column=0, sticky="w", pady=5)
entry_agencia = tk.Entry(frame, font=("Arial", 11), width=35, bg="#3d3d3d", fg="white", insertbackground="white", relief="flat", bd=1)
entry_agencia.grid(row=3, column=0, pady=5)

tk.Label(frame, text="CPF", bg="#2d2d2d", fg="#ffffff", font=("Arial", 10)).grid(row=4, column=0, sticky="w", pady=5)
entry_cpf = tk.Entry(frame, font=("Arial", 11), width=35, bg="#3d3d3d", fg="white", insertbackground="white", relief="flat", bd=1)
entry_cpf.grid(row=5, column=0, pady=5)

# Botões
btn_cadastrar = ttk.Button(janela, text="CADASTRAR CONTA", style="Accent.TButton", command=cadastrar)
btn_cadastrar.pack(pady=15)

btn_login = ttk.Button(janela, text="Já tenho conta • Fazer Login", command=abrir_janela_login)
btn_login.pack(pady=5)

# Rodapé
rodape = tk.Label(janela, text="© 2026 Banco Digital - Todos os direitos reservados", 
                  font=("Arial", 8), fg="#555555", bg="#1e1e1e")
rodape.pack(side="bottom", pady=15)

janela.mainloop()