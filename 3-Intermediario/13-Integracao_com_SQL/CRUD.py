

# CRUDE

#CREATOR
#READ
#UPADATE
#DELETE



import mysql.connector

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="B7273br8925$",
    database="bdyoutube"
)

cursor= conexao.cursor()


# CREATE 

#cursor= conexao.cursor()
#nome_produto= "Chocolate"
#valor= 10


#comando= 'INSERT INTO vendas (nome_produto, valor) VALUES ("{}", {})'.format(nome_produto, valor)
#cursor.execute(comando)
#conexao.commit()


# READ

#comando= 'SELECT * FROM vendas;'
#cursor= conexao.cursor()
#cursor.execute(comando)
#resultado= cursor.fetchall()
#print(resultado)

# UPDATE

#nome_produto= "Todinho"
#valor= 6
#comando= f'UPDATE vendas SET valor = {valor} WHERE nome_produto = "{nome_produto}"'
#cursor= conexao.cursor()
#cursor.execute(comando)
#conexao.commit()


# DELETE

#nome_produto= "Todinho"
#comando= f'DELETE FROM  vendas  WHERE nome_produto = "{nome_produto}"'
#ursor.execute(comando)
#conexao.commit()


cursor.close()
conexao.close()



