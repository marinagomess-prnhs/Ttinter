from tkinter import *
from tkinter import ttk

root = Tk()

class App():
    def __init__(self):
        self.root = root
        self.tela()
        self.frames()
        self.widgetsFrame1()
        self.listaFrame2()
        root.mainloop()

    def tela(self):
        self.root.title("Tela de Login")
        self.root.configure(background="#1e3743")
        self.root.geometry("700x500")
        self.root.resizable(True, True)
        self.root.maxsize(width=900, height=700)
        self.root.minsize(width=500, height=400)

    def frames(self):
        self.frame1 = Frame(self.root, bd=4, bg="#dfe3ee",
                            highlightbackground="#759fe6", highlightthickness=3)
        self.frame1.place(relx=0.02, rely=0.5, relwidth=0.96, relheight=0.46)
        self.frame2 = Frame(self.root, bd=4, bg="#dfe3ee",
                            highlightbackground="#759fe6",
                            highlightthickness=3)
        self.frame2.place(relx=0.02, rely=0.5, relwidth=0.96, relheight=0.46)

    def widgetsFrame1(self):
        #bg: cor do fundo, fg: cor do texto
        #font: tipo da fonte, composto por três valores
        #1º estilo da fonte, 2º tamanho , 3º tipo(que # pode ser negrito, itálico ou normal)
        self.btLimpar = Button(self.frame1, text="Limpar",
                                bd=2, bg="#107de2" , 
                                fg="white", 
                                font=("verdana", 9 , "bold"))
        self.btLimpar.place(relx=0.2, rely=0.1, 
                            relwidth=0.1, relheight=0.15)
        self.btBuscar = Button(self.frame1, text="Buscar",
                               bd=2, bg="#107de2" , 
                                fg="white", 
                                font=("verdana", 9 , "bold"))
        self.btBuscar.place(relx=0.31, rely=0.1,
                             relwidth=0.1, relheight=0.15)
        self.btNovo = Button(self.frame1, text="Novo",
                            bd=2, bg="#107de2" , 
                                fg="white", 
                                font=("verdana", 9 , "bold"))
        self.btNovo.place(relx=0.6, rely=0.1, 
                          relwidth=0.1, relheight=0.15)
        self.btAlterar = Button(self.frame1, text="Alterar",
                                bd=2, bg="#107de2" , 
                                fg="white", 
                                font=("verdana", 9 , "bold"))
        self.btAlterar.place(relx=0.71, rely=0.1, 
                             relwidth=0.1, relheight=0.15)
        self.btApagar = Button(self.frame1, text="Apagar",
                               bd=2, bg="#107de2" , 
                                fg="white", 
                                font=("verdana", 9 , "bold"))
        self.btApagar.place(relx=0.82, rely=0.1, 
                            relwidth=0.1, relheight=0.15)
            #Label e  Entry de código

        self.lbCodigo = Label(self.frame1, text="Código",
                              bg="#dfe3ee", fg="#107de2")
        self.lbCodigo.place(relx=0.05, rely=0.05)
        self.codigoEntry = Entry(self.frame1)
        self.codigoEntry.place(relx=0.05, rely=0.15, relwidth=0.08)

        #Label e  Entry de nome
        self.lbNome = Label(self.frame1, text="Nome",
                            bg="#dfe3ee", fg="#107de2")
        self.lbNome.place(relx=0.05, rely=0.35)
        self.nomeEntry = Entry(self.frame1)
        self.nomeEntry.place(relx=0.05, rely=0.45, relwidth=0.8)

        #Label e  Entry de telefone
        self.lbTelefone = Label(self.frame1, text="Telefone",
                                bg="#dfe3ee", fg="#107de2")
        self.lbTelefone.place(relx=0.05, rely=0.6)
        self.telefoneEntry = Entry(self.frame1)
        self.telefoneEntry.place(relx=0.05, rely=0.7, relwidth=0.4)

        #Label e  Entry de cidade
        self.lbCidade = Label(self.frame1, text="Cidade",
                              bg="#dfe3ee", fg="#107de2")
        self.lbCidade.place(relx=0.5, rely=0.6)
        self.cidadeEntry = Entry(self.frame1)
        self.cidadeEntry.place(relx=0.5, rely=0.7, relwidth=0.4)

        def listaFrame2(self): 
            self.listaCli = ttk.Treeview(self.frame2, height=3,
                                        column=("col1", "col2", "col3", "col4"))
            self.listaCli.heading("#0", text="")
            self.listaCli.heading("#1", text="Código")
            self.listaCli.heading("#2", text="Nome")
            self.listaCli.heading("#3", text="Telefone")
            self.listaCli.heading("#4", text="Cidade")
            
            self.listaCli.column("#0", width=1)
            self.listaCli.column("#1", width=50)
            self.listaCli.column("#2", width=200)
            self.listaCli.column("#3", width=125)
            self.listaCli.column("#4", width=125)
            
            self.listaCli.place(relx=0.01, rely=0.1, relwidth=0.95, relheight=0.85)

            self.scrollLista = Scrollbar(self.frame2, orient="vertical")
            self.listaCli.configure(yscrollcommand=self.scrollLista.set)
            self.scrollista.configure(command=self.listaCli.yview)

            self.scrollLista.place(relx=0.96, rely=0.1, relwidth=0.04, relheight=0.85)
            



        App()