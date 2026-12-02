
import streamlit as st

def Create(cursor, conexao):

    st.subheader("Cadastrar Novo Aluno")

    nome = st.text_input('Informe o nome do aluno:')

    peso = st.number_input(
        'Informe o peso do aluno (kg):',
        min_value=0.0,
        step=0.01,
        format="%.2f"
    )

    if st.button('Cadastrar Aluno'):

        if nome.strip() and peso > 0:

            comando = '''
                INSERT INTO alunos (nome, peso)
                VALUES (%s, %s)
            '''

            cursor.execute(comando, (nome.strip(), peso))
            conexao.commit()

            st.success('Aluno cadastrado com sucesso!')

        else:
            st.error(
                'Por favor, informe um nome válido '
                'e um peso maior que zero.'
            )
