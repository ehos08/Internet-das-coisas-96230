import customtkinter as ctk
import os
ctk.set_appearance_mode('dark')

#set janela
janela = ctk.CTk()

#Tamanho janela
janela.geometry('600x400')

#negar modificação da resoluçao
janela.resizable(False,False)

#Alterar título
janela.title('ClonaCartão.apk')

#Ícone da janela
janela.iconbitmap('LogoClonaCartaoApk.ico')

#Elementos internos da janela
#Título
titulo = ctk.CTkLabel(janela,
                      text = 'APK 100% confiável',
                      text_color = 'red',
                      font = ('Helvetica', 35, 'italic'))
titulo.pack(pady = 40)

#login
caixa_login = ctk.CTkEntry(janela,
                           width= 300,
                           height= 30,
                           placeholder_text= 'Informe o seu CPF',
                           placeholder_text_color= 'gray',
                           border_color= 'red')
caixa_login.pack()

#senha
caixa_senha = ctk.CTkEntry(janela,
                           width= 300,
                           height= 30,
                           placeholder_text= 'Informe o número do seu cartão',
                           placeholder_text_color= 'gray',
                           border_color= 'red')
caixa_senha.pack(pady = 10)

#bo
botao = ctk.CTkButton(janela,
                      text= 'Acessar',
                      width= 120,
                      height= 15,
                      font= ('Helvetica', 35, 'italic'),
                      fg_color= 'red',
                      text_color= 'black')
botao.pack(pady = 20)

janela.mainloop()
os.system('clear||cls')