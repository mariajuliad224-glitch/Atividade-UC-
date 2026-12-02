
import streamlit as st
import pandas as pd

def Delete(cursor, conexao):

    st.subheader("Remover Aluno")

    ver_lista = st.radio(
        'Deseja visualizar a lista de alunos antes de excluir?',
        ('Sim', 'Não')
    )

    if ver_lista == 'Sim':

        comando = 'SELECT * FROM alunos'

        cursor.execute(comando)

        resultado = cursor.fetchall()

        if resultado:

            colunas = [desc[0] for desc in cursor.description]

            tabela = pd.DataFrame(
                resultado,
                columns=colunas
            )

            st.write("Lista de Alunos:")

            st.dataframe(
                tabela,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("Nenhum aluno encontrado.")

    opcao = st.selectbox(
        "Escolha um critério para exclusão:",
        ["Selecione", "ID", "Nome"]
    )

    if opcao == "ID":

        id_aluno = st.text_input(
            'Informe o ID do aluno:'
        )

        if st.button('Excluir por ID'):

            if id_aluno.strip():

                comando = 'DELETE FROM alunos WHERE id = %s'

                cursor.execute(comando, (id_aluno.strip(),))

                conexao.commit()

                if cursor.rowcount > 0:
                    st.success('Aluno excluído com sucesso!')
                else:
                    st.warning('Nenhum aluno encontrado com esse ID.')

            else:
                st.error('Informe um ID válido.')

    elif opcao == "Nome":

        nome_aluno = st.text_input(
            'Informe o nome do aluno:'
        )

        if st.button('Excluir por Nome'):

            if nome_aluno.strip():

                comando = 'DELETE FROM alunos WHERE nome = %s'

                cursor.execute(comando, (nome_aluno.strip(),))

                conexao.commit()

                if cursor.rowcount > 0:
                    st.success('Aluno excluído com sucesso!')
                else:
                    st.warning('Nenhum aluno encontrado com esse nome.')

            else:
                st.error('Informe um nome válido.')

    elif opcao == "Selecione":

        st.warning('Selecione uma opção para exclusão.')
