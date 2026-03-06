import tkinter as tk
import pyautogui
import threading
from time import sleep

monitorando = False
contador = 0

janela = tk.Tk()
janela.title("Monitoramento de Pixel")
largura = 250
altura = 250
largura_tela = janela.winfo_screenwidth()
altura_tela = janela.winfo_screenheight()
pos_x = int(largura_tela / 2 - largura / 2)
pos_y = int(altura_tela / 2 - altura / 2)
janela.geometry(f"{largura}x{altura}+{pos_x}+{pos_y}")

label_x = tk.Label(janela, text="Coordenada X:")
label_x.pack()

entrada_x = tk.Entry(janela)
entrada_x.pack()

label_y = tk.Label(janela, text="Coordenada Y:")
label_y.pack()

entrada_y = tk.Entry(janela)
entrada_y.pack()

def monitorar_pixel(x, y, cor_inicial):

    global contador

    while monitorando:
        cor_atual = pyautogui.pixel(x, y)

        if cor_atual != cor_inicial:
            print("Mudança detectada!", cor_atual)
            cor_inicial = cor_atual
            contador += 1
            
            label_contador.config(text=f"Mudanças detectadas: {contador}")
        
        sleep(0.5)

def iniciar_monitoramento():

    global monitorando
    monitorando = True

    x = int(entrada_x.get())
    y = int(entrada_y.get())

    cor_inicial = pyautogui.pixel(x, y)

    thread = threading.Thread(target=monitorar_pixel, args=(x, y, cor_inicial))
    thread.start()

    print(f"Monitoramento pixel em: {x}, {y}")
    print("Cor inicial: ", cor_inicial)

def parar_monitoramento():
    global monitorando
    monitorando=False
    print("Monitoramento encerrado!")

def capturar_posicao():

    print("Posicione o mouse em 3 segundos...")
    sleep(3)

    x, y = pyautogui.position()

    entrada_x.delete(0, tk.END)
    entrada_y.delete(0, tk.END)

    entrada_x.insert(0, x)
    entrada_y.insert(0, y)

botao_capturar = tk.Button(janela, text="Capturar posição do mouse", command=capturar_posicao)
botao_capturar.pack(pady=10)

label_contador = tk.Label(janela, text="Mudanças detectadas: 0")
label_contador.pack()

botao_iniciar = tk.Button(janela, text="Iniciar Monitoramento", command=iniciar_monitoramento)
botao_iniciar.pack(pady=17)

botao_parar = tk.Button(janela, text="Parar Monitoramento", command=parar_monitoramento)
botao_parar.pack()

janela.mainloop()