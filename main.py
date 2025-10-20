import customtkinter as ctk
import requests
import mysql.connector
import datetime

class App(ctk.CTk):
    # Cria o workspace. Aqui é onde se tem acesso a todas as ferramentas do software 
    def workspace(self):
        #Aba Lateral .É por ela que iremos navegar pelas ferramentas
        self.quadro_de_navegacao = ctk.CTkFrame(self, fg_color = "white", width = 200)
        self.quadro_de_navegacao.place(x = 0, y = 0, relheight = 1.1)
        #aba superior. Aqui nos teremos ferramentas e opões. ela sera dividida em duas areas superiores: a de ferramentas e a de opções/configuraçõs.
        self.quadro_superior = ctk.CTkFrame(self, height = 120, fg_color = "white", corner_radius = 0)
        self.quadro_superior.place(x = 210, y = 0, relwidth = 1.0)
        #quadro de visualização. Ele fica a direita inferior e ocupa boa parte da tela. nele nó veremos os dados de 
        # que foram selecionados na aba da esquerda.
        self.quadro_de_trabalho = ctk.CTkFrame(self, fg_color = "grey")
        self.quadro_de_trabalho.place( x = 210, y = 130, relwidth = 1.1, relheight = 1.1)
    #funcionalidades de cada quadro
    # funionalidade do quadro esquerdo (menu de navegação)
    def menu_de_navegacao(self):
        #Frame que crias os botões da aba de navegação
        self.botoes_de_navegacao = ctk.CTkFrame(self, width = 190, fg_color = "white")
        self.botoes_de_navegacao.place( x = 5, y = 135, relheight = 1)
        #botões da aba de navegação
        botao1 = ctk.CTkButton(self.botoes_de_navegacao, text = "Botão 1 Cadastros", fg_color = "black",
                                    command = self.cadastros)
        botao2 = ctk.CTkButton(self.botoes_de_navegacao, text = "Botão 2 some os botões", fg_color = "black",
                                    command = self.apagador)
        botao3 = ctk.CTkButton(self.botoes_de_navegacao, text = "Botão 3", fg_color = "black")
        botao4 = ctk.CTkButton(self.botoes_de_navegacao, text = "Botão 4", fg_color = "black")
        botao5 = ctk.CTkButton(self.botoes_de_navegacao, text = "Botão 5", fg_color = "black")
        botao6 = ctk.CTkButton(self.botoes_de_navegacao, text = "Botão 6", fg_color = "black")
        botao7 = ctk.CTkButton(self.botoes_de_navegacao, text = "Botão 7", fg_color = "black")
        #Mostrar os botões na janela
        botao1.place(relx = 0.125, y = 40)
        botao2.place(relx = 0.125, y = 120)
        botao3.place(relx = 0.125, y = 200)
        botao4.place(relx = 0.125, y = 280)
        botao5.place(relx = 0.125, y = 360)
        botao6.place(relx = 0.125, y = 440)  
        botao7.place(relx = 0.125, y = 520)
    #coleta so dados de um novo produto que será adcionado ao banco de dados
    def produto(self):
        #apaga todos os Frames exceto a pagina de navegação
        self.apagador()
        #Cria o frame para coleta dos dados do novo produto
        self.pagina_de_produto = ctk.CTkFrame(self, width = 190, fg_color = "white")
        self.pagina_de_produto.place(x = 220, y = 140, relheight = 1, relwidth = 1)
        #botton de salvar os dados. ele envia os dados ao SGBD
        salvar = ctk.CTkButton(self.pagina_de_produto, text = "Salvar",fg_color = "black", command = self.armazena)
        salvar.place(relx = 0.675, rely = 0.7)
        #labels
        label1 = ctk.CTkLabel(self.pagina_de_produto, text = "Label 1 Nome do produto", fg_color = "black")
        label2 = ctk.CTkLabel(self.pagina_de_produto, text = "Label 2 preço sugerido do produto ", fg_color = "black")
        label3 = ctk.CTkLabel(self.pagina_de_produto, text = "Label 3 quantidade do lote do produto", fg_color = "black")
        label4 = ctk.CTkLabel(self.pagina_de_produto, text = "Label 1 subtotal do lote", fg_color = "black")
        label5 = ctk.CTkLabel(self.pagina_de_produto, text = "Label 1 frete do lote", fg_color = "black")
        label6 = ctk.CTkLabel(self.pagina_de_produto, text = "Label 1 imposto do lote", fg_color = "black")
        label1.place(x = 20, y =20)
        label2.place(x = 20, y =60)
        label3.place(x = 20, y =100)
        label4.place(x = 460, y =20)
        label5.place(x = 460, y =60)
        label6.place(x = 460, y =100)
        #entry's
        self.entry1p = ctk.CTkEntry(self.pagina_de_produto, placeholder_text = "entry 1")
        self.entry2p = ctk.CTkEntry(self.pagina_de_produto, placeholder_text = "entry 2")
        self.entry3p = ctk.CTkEntry(self.pagina_de_produto, placeholder_text = "entry 3")
        self.entry4p = ctk.CTkEntry(self.pagina_de_produto, placeholder_text = "entry 4")
        self.entry5p = ctk.CTkEntry(self.pagina_de_produto, placeholder_text = "entry 5")
        self.entry6p = ctk.CTkEntry(self.pagina_de_produto, placeholder_text = "entry 6")
        self.entry1p.place(x = 240, y =20)
        self.entry2p.place(x = 240, y =60)
        self.entry3p.place(x = 240, y =100)
        self.entry4p.place(x = 640, y =20)
        self.entry5p.place(x = 640, y =60)
        self.entry6p.place(x = 640, y =100)

    #coleta os dados de uma nova venda
    def venda(self):
        #limpa a tla para o novo frame que sera criado
        self.apagador()
        #resgata do banco de dados todos os produtos que foram cadastrados
        lista_de_produtos_cadastrados = [
            "seleione um produto",
            "item 1",
            "item 1",
            "item 3"
        ]
        #cria o frame que mostrara a pagina da nova venda
        self.pagina_de_venda = ctk.CTkFrame(self, width =190, fg_color = "white")
        self.pagina_de_venda.place(x = 220, y = 140, relheight = 1, relwidth = 1)
        #labels
        label1 = ctk.CTkLabel(self.pagina_de_venda, text = "Label 1 preço unitário", fg_color = "black")
        label2 = ctk.CTkLabel(self.pagina_de_venda, text = "Label 2 Nome do produto", fg_color = "black")
        label3 = ctk.CTkLabel(self.pagina_de_venda, text = "Label 3 margem de contribuição", fg_color = "black")
        label4 = ctk.CTkLabel(self.pagina_de_venda, text = "Label 1 data", fg_color = "black")
        label5 = ctk.CTkLabel(self.pagina_de_venda, text = "Label 1 unidades vendidas", fg_color = "black")
        label6 = ctk.CTkLabel(self.pagina_de_venda, text = "Label 1 id de venda", fg_color = "black")
        label1.place(x = 20, y =20)
        label2.place(x = 20, y =60)
        label3.place(x = 20, y =100)
        label4.place(x = 490, y =20)
        label5.place(x = 490, y =60)
        label6.place(x = 490, y =100)
        #entry's
        self.entry1v = ctk.CTkEntry(self.pagina_de_venda, placeholder_text = "entry 1")
        self.entry3v = ctk.CTkEntry(self.pagina_de_venda, placeholder_text = "entry 3")
        self.entry4v = ctk.CTkEntry(self.pagina_de_venda, placeholder_text = "entry 4")
        self.entry5v = ctk.CTkEntry(self.pagina_de_venda, placeholder_text = "entry 5")
        self.entry6v = ctk.CTkEntry(self.pagina_de_venda, placeholder_text = "entry 6")
        self.entry1v.place(x = 240, y =20)
        self.entry3v.place(x = 240, y =100)
        self.entry4v.place(x = 640, y =20)
        self.entry5v.place(x = 640, y =60)
        self.entry6v.place(x = 640, y =100)
        #caixa com uma lista de escolhas únicas
        self.lista2 = ctk.CTkComboBox(self.pagina_de_venda, values = lista_de_produtos_cadastrados, width = 240, height = 20)
        self.lista2.place(x = 240, y = 60)
        #lista com dados davenda
        self.vendas = []
        self.vendas.insert(0, self.entry1v.get())
        self.vendas.insert(2, self.entry3v.get())
        self.vendas.insert(3, self.entry4v.get())
        self.vendas.insert(4, self.entry5v.get())
        self.vendas.insert(5, self.entry6v.get())
    #Aqui é onde os dados são cadastrados. Cadastros de nova venda e novo protuto.
    def cadastros(self):
        self.pagina_de_cadastros = ctk.CTkFrame(self, width = 190, height = 100 , fg_color = "white")
        self.pagina_de_cadastros.place(x = 220, y = 140, relheight = 1, relwidth = 1)
        #botoes
        botao1 = ctk.CTkButton(self.pagina_de_cadastros, text = "Botão 1 cadastrar novo produto", fg_color = "black",
                                command = self.produto) 
        botao2 = ctk.CTkButton(self.pagina_de_cadastros, text = "Botão 2 cadastrar nova venda", fg_color = "black",
                            command = self.venda) 
        botao1.place(x = 20, y = 20)
        botao2.place(x = 20, y = 60)
    #limpa a tela do quadro_de_trabalho para a nova janela ser construída.
    def apagador(self):
        if hasattr (self, "botoes_de_navegacao"):self.botoes_de_navegacao.place_forget()  
        if hasattr (self, "pagina_de_cadastros"):self.pagina_de_cadastros.place_forget()
        if hasattr (self, "pagina_de_produto"):self.pagina_de_produto.place_forget() 
        if hasattr (self, "pagina_de_venda"):self.pagina_de_venda.place_forget()  
        self.menu_de_navegacao()
    #funcionalidades de SGBD
    def armazena(self):
        #lista com os dados dos cliente
        self.produtos = []
        self.produtos.insert(0, self.entry1p.get())
        self.produtos.insert(1, self.entry2p.get())
        self.produtos.insert(2, self.entry3p.get())
        self.produtos.insert(3, self.entry4p.get())
        self.produtos.insert(4, self.entry5p.get())
        self.produtos.insert(5, self.entry6p.get())
        n = 0
        for n in range(5): 
            print(f"{self.produtos[n]}") 
            n+=1       
        self.upload()
    def upload(self):
        #endereço do banco de dados
        conexao = mysql.connector.connect(
            host = "127.0.0.1",
            user = "root", 
            password = "", 
            database = "informacoes_de_usuarios",
            charset='utf8mb4', 
            collation='utf8mb4_general_ci'            
        )
        #
        if conexao.is_connected():
            conexao = mysql.connector.connect(
                host = "127.0.0.1",
                user = "root", 
                password = "", 
                database = "informacoes_de_usuarios",
                charset='utf8mb4', 
                collation='utf8mb4_general_ci'  
            )
            #informações do endereço do banco de dados local
            cursor = conexao.cursor()
            #valores que seram armazenados
            sql = "INSERT INTO produtos (Nome_do_produto, preco_sugerido_do_produto, quantidade_do_lote_do_produto, subtotal_do_lote, frete_do_lote, imposto_do_lote) values ( %s, %s, %s, %s, %s, %s)"
            valores = (self.produtos[0], self.produtos[1],self.produtos[2],self.produtos[3],self.produtos[4],self.produtos[5])
            #armazena os valortes na tabela do banco de dados 
            cursor.execute(sql, valores)
            conexao.commit()
    #verifica se a conexão com o banco de dados foi estabelecida
    def sinal(self):
        conexao = mysql.connector.connect(
            host = "127.0.0.1",
            user = "root", 
            password = "", 
            database = "informacoes_de_usuarios",
            charset='utf8mb4', 
            collation='utf8mb4_general_ci'            
        )
        #
        if conexao.is_connected():
            sinal = ctk.CTkLabel(self.quadro_superior, text = "connected", fg_color = "green")
            sinal.place(x = 60, y = 6)
        else:
            sinal = ctk.CTkLabel(self.quadro_superior, text = "no connected", fg_color = "red")
            sinal.place(x = 60, y = 6)     
    #inicia a classe
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("dark")
        self.title("Software de Gestão de Ecommerce Simples (SGES)")
        self.geometry("720x680")
        self.workspace()
        self.sinal()       
        self.menu_de_navegacao()
if __name__ == "__main__":
    app = App()
    app.mainloop()