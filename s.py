import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import tkinter as tk



dados2 = pd.read_excel('vendas.xlsx')
df =  pd.DataFrame(dados2)
print(df)



def estatitica():
    dados2 = pd.read_excel('vendas.xlsx')
    df =  pd.DataFrame(dados2)
    print(df)
    media  =  np.mean(df['vendas'])
    maior =  np.max(df['vendas'])
    menor = np.min(df['vendas'])


    esta =  df.describe()


    est.config(text=f'''
    ESTATITICA
    {esta}
    ''')


#     est.config(text =f'''    
# MÉDIA -  {media}
# ------------------------ 
# MAIOR VENDA - {maior}
# -----------------------
# MENOR VENDA - {menor}
#                     ''') 


    print(maior)
    print(menor)


    print(media)
    sns.lineplot(x =df['vendas'] , y = df['Meses'] )
    plt.title('DADOS DE VENDAS')


    plt.show()




root =  tk.Tk()


titulo =  tk.Label(root,text='GRAFICO COM SEABORN', font=('georgia', 16))
titulo.pack(pady=10)


texto = tk.Label(root, text = 'ESTATISTICA', font=('georgia', 15))
texto.pack(pady=10)


fr =  tk.Frame(root, bg='yellow')
fr.pack(pady=10)


est =  tk.Label(fr, text='',  font=('georgia', 13),bg='yellow')
est.pack(pady=10)


btn = tk.Button(root, text= 'Gerar estatistica', command=estatitica)
btn.pack(pady=10)




root.mainloop()














# # df =  pd.DataFrame(dados)
# sns.barplot(x  = df['Mês'], y = df['Vendas'])
# plt.show()


# sns.lineplot(x  = df['Vendedor'], y = df['Lucro'])
# plt.show()

    