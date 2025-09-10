import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import font
import re

class Cliente:
    """Classe para representar um cliente"""
    
    def __init__(self, nome, cpf, email, telefone, endereco):
        self.nome = nome
        self.cpf = cpf
        self.email = email
        self.telefone = telefone
        self.endereco = endereco
    
    def __str__(self):
        return f"Nome: {self.nome} | CPF: {self.cpf} | Email: {self.email}"

class SistemaClientes:
    """Classe principal para gerenciar o sistema de clientes"""
    
    def __init__(self):
        self.clientes = []
        self.root = tk.Tk()
        self.setup_gui()
    
    def setup_gui(self):
        """Configuração da interface gráfica"""
        self.root.title("Sistema de Cadastro de Clientes")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        # Configuração de fonte
        title_font = font.Font(family="Arial", size=16, weight="bold")
        label_font = font.Font(family="Arial", size=10)
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título
        title_label = tk.Label(main_frame, text="Sistema de Cadastro de Clientes", 
                              font=title_font, bg='#f0f0f0', fg='#2c3e50')
        title_label.pack(pady=(0, 20))
        
        # Frame para entrada de dados
        input_frame = tk.LabelFrame(main_frame, text="Dados do Cliente", 
                                   font=label_font, bg='#f0f0f0', fg='#2c3e50',
                                   relief='solid', bd=1)
        input_frame.pack(fill='x', pady=(0, 20))
        
        # Campos de entrada
        fields = [
            ("Nome Completo:", "nome"),
            ("CPF:", "cpf"),
            ("Email:", "email"),
            ("Telefone:", "telefone"),
            ("Endereço:", "endereco")
        ]
        
        self.entries = {}
        
        for i, (label_text, field_name) in enumerate(fields):
            # Label
            label = tk.Label(input_frame, text=label_text, font=label_font,
                           bg='#f0f0f0', fg='#2c3e50')
            label.grid(row=i, column=0, sticky='w', padx=10, pady=5)
            
            # Entry
            entry = tk.Entry(input_frame, font=label_font, width=40,
                           relief='solid', bd=1)
            entry.grid(row=i, column=1, padx=10, pady=5, sticky='ew')
            self.entries[field_name] = entry
        
        input_frame.columnconfigure(1, weight=1)
        
        # Frame para botões
        button_frame = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame.pack(fill='x', pady=(0, 20))
        
        # Botões
        btn_style = {'font': label_font, 'width': 15, 'height': 2, 'relief': 'solid', 'bd': 1}
        
        btn_cadastrar = tk.Button(button_frame, text="Cadastrar Cliente", 
                                 command=self.cadastrar_cliente,
                                 bg='#27ae60', fg='white', **btn_style)
        btn_cadastrar.pack(side='left', padx=5)
        
        btn_listar = tk.Button(button_frame, text="Listar Clientes", 
                              command=self.listar_clientes,
                              bg='#3498db', fg='white', **btn_style)
        btn_listar.pack(side='left', padx=5)
        
        btn_remover = tk.Button(button_frame, text="Remover Cliente", 
                               command=self.remover_cliente,
                               bg='#e74c3c', fg='white', **btn_style)
        btn_remover.pack(side='left', padx=5)
        
        btn_limpar = tk.Button(button_frame, text="Limpar Campos", 
                              command=self.limpar_campos,
                              bg='#95a5a6', fg='white', **btn_style)
        btn_limpar.pack(side='left', padx=5)
        
        # Frame para lista de clientes
        list_frame = tk.LabelFrame(main_frame, text="Lista de Clientes", 
                                  font=label_font, bg='#f0f0f0', fg='#2c3e50',
                                  relief='solid', bd=1)
        list_frame.pack(fill='both', expand=True)
        
        # Treeview para mostrar clientes
        columns = ('Nome', 'CPF', 'Email', 'Telefone', 'Endereço')
        self.tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=10)
        
        # Configurar colunas
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, minwidth=100)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Posicionamento
        self.tree.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scrollbar.pack(side='right', fill='y', pady=10)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Pronto para cadastrar clientes")
        status_bar = tk.Label(main_frame, textvariable=self.status_var, 
                            bg='#ecf0f1', relief='sunken', anchor='w')
        status_bar.pack(fill='x', side='bottom')
    
    def validar_cpf(self, cpf):
        """Validação básica de CPF"""
        # Remove caracteres não numéricos
        cpf = re.sub(r'[^0-9]', '', cpf)
        
        # Verifica se tem 11 dígitos
        if len(cpf) != 11:
            return False
        
        # Verifica se todos os dígitos são iguais
        if cpf == cpf[0] * 11:
            return False
        
        return True
    
    def validar_email(self, email):
        """Validação básica de email"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def cpf_existe(self, cpf):
        """Verifica se CPF já existe no sistema"""
        cpf_limpo = re.sub(r'[^0-9]', '', cpf)
        for cliente in self.clientes:
            if re.sub(r'[^0-9]', '', cliente.cpf) == cpf_limpo:
                return True
        return False
    
    def cadastrar_cliente(self):
        """Cadastra um novo cliente"""
        # Obter dados dos campos
        nome = self.entries['nome'].get().strip()
        cpf = self.entries['cpf'].get().strip()
        email = self.entries['email'].get().strip()
        telefone = self.entries['telefone'].get().strip()
        endereco = self.entries['endereco'].get().strip()
        
        # Validações
        if not all([nome, cpf, email, telefone, endereco]):
            messagebox.showerror("Erro", "Todos os campos devem ser preenchidos!")
            return
        
        if not self.validar_cpf(cpf):
            messagebox.showerror("Erro", "CPF inválido! Digite apenas números (11 dígitos).")
            return
        
        if not self.validar_email(email):
            messagebox.showerror("Erro", "Email inválido!")
            return
        
        if self.cpf_existe(cpf):
            messagebox.showerror("Erro", "CPF já cadastrado no sistema!")
            return
        
        # Criar e adicionar cliente
        cliente = Cliente(nome, cpf, email, telefone, endereco)
        self.clientes.append(cliente)
        
        # Limpar campos
        self.limpar_campos()
        
        # Atualizar lista
        self.atualizar_lista()
        
        # Mostrar mensagem de sucesso
        messagebox.showinfo("Sucesso", f"Cliente {nome} cadastrado com sucesso!")
        self.status_var.set(f"Cliente cadastrado: {nome}")
    
    def listar_clientes(self):
        """Lista todos os clientes cadastrados"""
        if not self.clientes:
            messagebox.showinfo("Informação", "Nenhum cliente cadastrado.")
            return
        
        self.atualizar_lista()
        self.status_var.set(f"Total de clientes: {len(self.clientes)}")
    
    def atualizar_lista(self):
        """Atualiza a lista de clientes na interface"""
        # Limpar lista atual
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Adicionar clientes à lista
        for cliente in self.clientes:
            self.tree.insert('', 'end', values=(
                cliente.nome,
                cliente.cpf,
                cliente.email,
                cliente.telefone,
                cliente.endereco
            ))
    
    def remover_cliente(self):
        """Remove um cliente pelo CPF"""
        # Criar janela para entrada do CPF
        dialog = tk.Toplevel(self.root)
        dialog.title("Remover Cliente")
        dialog.geometry("300x150")
        dialog.configure(bg='#f0f0f0')
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Centralizar janela
        dialog.geometry("+%d+%d" % (self.root.winfo_rootx() + 50, 
                                   self.root.winfo_rooty() + 50))
        
        # Label e Entry para CPF
        tk.Label(dialog, text="Digite o CPF do cliente a ser removido:", 
                bg='#f0f0f0').pack(pady=10)
        
        cpf_entry = tk.Entry(dialog, width=30)
        cpf_entry.pack(pady=5)
        cpf_entry.focus()
        
        def confirmar_remocao():
            cpf = cpf_entry.get().strip()
            
            if not cpf:
                messagebox.showerror("Erro", "Digite um CPF!")
                return
            
            # Procurar cliente
            cpf_limpo = re.sub(r'[^0-9]', '', cpf)
            cliente_encontrado = None
            
            for cliente in self.clientes:
                if re.sub(r'[^0-9]', '', cliente.cpf) == cpf_limpo:
                    cliente_encontrado = cliente
                    break
            
            if not cliente_encontrado:
                messagebox.showerror("Erro", "Cliente não encontrado!")
                return
            
            # Confirmar remoção
            resposta = messagebox.askyesno("Confirmar", 
                                         f"Deseja remover o cliente:\n{cliente_encontrado.nome}?")
            
            if resposta:
                self.clientes.remove(cliente_encontrado)
                self.atualizar_lista()
                messagebox.showinfo("Sucesso", "Cliente removido com sucesso!")
                self.status_var.set(f"Cliente removido: {cliente_encontrado.nome}")
                dialog.destroy()
        
        # Botões
        btn_frame = tk.Frame(dialog, bg='#f0f0f0')
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Remover", command=confirmar_remocao,
                 bg='#e74c3c', fg='white', width=10).pack(side='left', padx=5)
        
        tk.Button(btn_frame, text="Cancelar", command=dialog.destroy,
                 bg='#95a5a6', fg='white', width=10).pack(side='left', padx=5)
        
        # Bind Enter key
        cpf_entry.bind('<Return>', lambda e: confirmar_remocao())
    
    def limpar_campos(self):
        """Limpa todos os campos de entrada"""
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.status_var.set("Campos limpos")
    
    def executar(self):
        """Executa o sistema"""
        self.root.mainloop()

# Função principal
def main():
    """Função principal do programa"""
    sistema = SistemaClientes()
    sistema.executar()

if __name__ == "__main__":
    main()