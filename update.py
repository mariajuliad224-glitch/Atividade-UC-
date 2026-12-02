
import streamlit as st

def Update(cursor, conexao):

    st.subheader("Editar Cadastro")

    nome_aluno = st.text_input(
        'Informe o nome do aluno:'
    )

    peso = st.number_input(
        'Informe o novo peso do aluno (kg):',
        min_value=0.0,
        step=0.01,
        format="%.2f"
    )

    if st.button('Atualizar Aluno'):

        if nome_aluno.strip() and peso > 0:

            comando = '''
                UPDATE alunos
                SET peso = %s
                WHERE nome = %s
            '''

            cursor.execute(
                comando,
                (peso, nome_aluno.strip())
            )

            conexao.commit()

            if cursor.rowcount > 0:
                st.success(
                    f'Peso do aluno {nome_aluno} '
                    f'atualizado para {peso:.2f} kg!'
                )
            else:
                st.warning(
                    'Nenhum aluno encontrado com esse nome.'
                )

        else:
            st.error(
                'Informe um nome válido e um peso maior que zero.'
            )
