import customtkinter as ctk
import requests
import mysql.connector

class App(ctk.CTk):

    # Cria a pagina incial do softwre. Aqui voce deve preencher o nome da sua empresa
    def workspace(self):
        print("Hellow World")
        #Aba Lateral .É por ela que iremos navegar pelas lojas, suas variaveis e produtos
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
        self.botoes_de_navegacao = ctk.CTkFrame(self, width = 190, fg_color = "white")
        self.botoes_de_navegacao.place( x = 5, y = 135, relheight = 1)
        #cria os botões
        self.botao1 = ctk.CTkButton(self.botoes_de_navegacao, text = "Botão 1 Cadastros", fg_color = "black")
        self.botao2 = ctk.CTkButton(self.botoes_de_navegacao, text = "Botão 2 some os botões", fg_color = "black",
                                    command = self.apagador)
        self.botao3 = ctk.CTkButton(self.botoes_de_navegacao, text = "Botão 3", fg_color = "black")
        self.botao4 = ctk.CTkButton(self.botoes_de_navegacao, text = "Botão 4", fg_color = "black")
        self.botao5 = ctk.CTkButton(self.botoes_de_navegacao, text = "Botão 5", fg_color = "black")
        self.botao6 = ctk.CTkButton(self.botoes_de_navegacao, text = "Botão 6", fg_color = "black")
        self.botao7 = ctk.CTkButton(self.botoes_de_navegacao, text = "Botão 7", fg_color = "black")
        #Mostrar os botões na janela
        self.botao1.place(relx = 0.125, y = 40)
        self.botao2.place(relx = 0.125, y = 120)
        self.botao3.place(relx = 0.125, y = 200)
        self.botao4.place(relx = 0.125, y = 280)
        self.botao5.place(relx = 0.125, y = 360)
        self.botao6.place(relx = 0.125, y = 440)  
        self.botao7.place(relx = 0.125, y = 520)       
    #limpa a tela do quadro_de_trabalho para a nova janela ser construída.
    def apagador(self):
        print(" estou aqui ;)")
        if hasattr (self, "botoes_de_navegacao"):self.botoes_de_navegacao.place_forget()
    #     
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