import customtkinter as ctk
import requests
import mysql.connector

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
        salvar = ctk.CTkButton(self.pagina_de_produto, text = "Salvar",fg_color = "black")
        salvar.place(relx = 0.675, rely = 0.7)
        #labels
        label1 = ctk.CTkLabel(self.pagina_de_produto, text = "Label 1 Nome do produto", fg_color = "black")
        label2 = ctk.CTkLabel(self.pagina_de_produto, text = "Label 2 preço do produto sugertido", fg_color = "black")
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
        entry1 = ctk.CTkEntry(self.pagina_de_produto, placeholder_text = "entry 1")
        entry2 = ctk.CTkEntry(self.pagina_de_produto, placeholder_text = "entry 2")
        entry3 = ctk.CTkEntry(self.pagina_de_produto, placeholder_text = "entry 3")
        entry4 = ctk.CTkEntry(self.pagina_de_produto, placeholder_text = "entry 4")
        entry5 = ctk.CTkEntry(self.pagina_de_produto, placeholder_text = "entry 5")
        entry6 = ctk.CTkEntry(self.pagina_de_produto, placeholder_text = "entry 6")
        entry1.place(x = 240, y =20)
        entry2.place(x = 240, y =60)
        entry3.place(x = 240, y =100)
        entry4.place(x = 640, y =20)
        entry5.place(x = 640, y =60)
        entry6.place(x = 640, y =100)
    #coleta os dados de uma nova venda
    def venda(self):
        #limpa a tla para o novo frame que sera criado
        self.apagador()
        #resgata do banco de dados todos os produtos que foram cadastrados
        lista_de_produtos_cadastrados = {}
        #cria o frame que mostrara a pagina da nova venda
        self.pagina_de_venda = ctk.CTkFrame(self, width =190, fg_color = "white")
        self.pagina_de_venda.place(x = 220, y = 140, relheight = 1, relwidth = 1)
        #labels
        label1 = ctk.CTkLabel(self.pagina_de_venda, text = "Label 1 Nome do produto", fg_color = "black")
        label2 = ctk.CTkLabel(self.pagina_de_venda, text = "Label 2 subtotal da venda", fg_color = "black")
        label3 = ctk.CTkLabel(self.pagina_de_venda, text = "Label 3 margem de contribuição", fg_color = "black")
        label4 = ctk.CTkLabel(self.pagina_de_venda, text = "Label 1 subtotal do lote", fg_color = "black")
        label5 = ctk.CTkLabel(self.pagina_de_venda, text = "Label 1 frete do lote", fg_color = "black")
        label6 = ctk.CTkLabel(self.pagina_de_venda, text = "Label 1 imposto do lote", fg_color = "black")
        label1.place(x = 20, y =20)
        label2.place(x = 20, y =60)
        label3.place(x = 20, y =100)
        label4.place(x = 460, y =20)
        label5.place(x = 460, y =60)
        label6.place(x = 460, y =100)
        #entry's
        entry1 = ctk.CTkEntry(self.pagina_de_venda, placeholder_text = "entry 1")
        entry3 = ctk.CTkEntry(self.pagina_de_venda, placeholder_text = "entry 3")
        entry4 = ctk.CTkEntry(self.pagina_de_venda, placeholder_text = "entry 4")
        entry5 = ctk.CTkEntry(self.pagina_de_venda, placeholder_text = "entry 5")
        entry6 = ctk.CTkEntry(self.pagina_de_venda, placeholder_text = "entry 6")
        entry1.place(x = 240, y =20)
        entry3.place(x = 240, y =100)
        entry4.place(x = 640, y =20)
        entry5.place(x = 640, y =60)
        entry6.place(x = 640, y =100)
        #caixa com uma lista de escolhas únicas
        lista2 = ctk.CTkComboBox(self.pagina_de_venda, lista_de_produtos_cadastrados, width = 240, height = 20, fg_color = "black")
        lista2.place(x = 240, y = 20)
        lista_de_produtos_cadastrados.set("Selecione um produto")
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
    #inicia a classe
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("dark")
        self.title("Software de Gestão de Ecommerce Simples (SGES)")
        self.geometry("720x680")
        self.workspace()
        self.menu_de_navegacao()
if __name__ == "__main__":
    app = App()
    app.mainloop()