
import streamlit as st
import mysql.connector

from modelos.create import Create
from modelos.read import Read
from modelos.update import Update
from modelos.delete import Delete


conexao = mysql.connector.connect(
    host='127.0.0.1',
    user='root',
    password='',
    database='cadastro'
)

cursor = conexao.cursor()


def main():

    st.title("Sistema de Cadastro de Alunos")

    menu = [
        'Cadastrar Novo Aluno',
        'Consultar Alunos',
        'Editar Cadastro',
        'Remover Aluno',
        'Sair'
    ]

    escolha = st.sidebar.selectbox(
        "Escolha uma opção:",
        menu
    )

    if escolha == 'Cadastrar Novo Aluno':
        Create(cursor, conexao)

    elif escolha == 'Consultar Alunos':
        Read(cursor, conexao)

    elif escolha == 'Editar Cadastro':
        Update(cursor, conexao)

    elif escolha == 'Remover Aluno':
        Delete(cursor, conexao)

    elif escolha == 'Sair':
        st.success("Programa encerrado.")
        cursor.close()
        conexao.close()
        st.stop()


if __name__ == '__main__':
    main()
