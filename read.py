
import streamlit as st
import pandas as pd

def Read(cursor, conexao):

    st.subheader("Relatório de Alunos Matriculados")

    comando = 'SELECT * FROM alunos'

    cursor.execute(comando)

    resultado = cursor.fetchall()

    if resultado:

        colunas = [desc[0] for desc in cursor.description]

        tabela = pd.DataFrame(
            resultado,
            columns=colunas
        )

        # Formatação da data de nascimento
        if 'nascimento' in tabela.columns:

            tabela['nascimento'] = pd.to_datetime(
                tabela['nascimento'],
                errors='coerce'
            ).dt.strftime('%d/%m/%Y')

        # Exibição da tabela interativa
        st.dataframe(
            tabela,
            use_container_width=True,
            hide_index=True
        )

        st.caption(f"Total de alunos cadastrados: {len(tabela)}")

    else:

        st.info("Nenhum aluno cadastrado.")
