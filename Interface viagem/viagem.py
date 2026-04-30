import os
import customtkinter as ctk
ctk.set_appearance_mode('dark')

janelaViagem = ctk.CTk()
janelaViagem.geometry('640x400')
janelaViagem.resizable(False,False)

janelaViagem.title('Calculador de viagem')

def calcular():
    distancia = float(caixaDistancia.get())
    consumo = float(caixaConsumo.get())
    preco = float(caixaPreco.get())

    gasto = (distancia / consumo) * preco

    resultado = ctk.CTkLabel(janelaViagem,
                             text= f'O gasto total da viagem é: R$ {gasto:.2f}',
                             text_color= 'orange',
                             font= ('Helvetica', 20, 'italic'))
    resultado.pack(pady=20)
    
botaoCalcular = ctk.CTkButton(janelaViagem,
                              text= 'Calcular',
                              width= 120,
                              height= 30,
                              font= ('Helvetica', 20, 'italic'),
                              fg_color= 'orange',
                              text_color= 'black',
                              command= calcular)

titulo = ctk.CTkLabel(janelaViagem,
                      text = 'Calcule os gastos da sua viagem',
                      text_color= 'orange',
                      font= ('Helvetica', 25, 'italic'))
titulo.pack(pady=20)

caixaDistancia = ctk.CTkEntry(janelaViagem,
                              width =250,
                              height =30,
                              placeholder_text= 'informe a distância da viagem em KM',
                              placeholder_text_color='darkgray',
                              border_color= 'gray')
caixaDistancia.pack(pady=20)

caixaConsumo = ctk.CTkEntry(janelaViagem,
                              width =250,
                              height =30,
                              placeholder_text= 'informe o consumo de combustível do veículo(km/l)',
                              placeholder_text_color='darkgray',
                              border_color= 'gray')
caixaConsumo.pack(pady=20)

caixaPreco = ctk.CTkEntry(janelaViagem,
                              width =250,
                              height =30,
                              placeholder_text= 'informe o preço atual do combustível (R$)',
                              placeholder_text_color='darkgray',
                              border_color= 'gray')
caixaPreco.pack(pady=20)

janelaViagem.mainloop()
os.system('clear||cls')
