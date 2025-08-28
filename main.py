
import streamlit as st
import openai
import os

# -----------------------------
# Set your OpenAI API key
# -----------------------------
openai.api_key = os.getenv("OPENAI_API_KEY", "")

if not openai.api_key:
    st.warning("Please set your OpenAI API key in the environment variable 'OPENAI_API_KEY'.")

# -----------------------------
# Streamlit UI
# -----------------------------
st.title("SQL Server SP → DBT Model Generator (Snowflake)")

# File uploader
uploaded_file = st.file_uploader("Upload your SQL Server Stored Procedure (.sql)", type=["sql"])

# Model name input
model_name = st.text_input("Enter DBT model name", "my_dbt_model")

if uploaded_file is not None and model_name:
    # Read uploaded file
    sp_sql = uploaded_file.read().decode("utf-8")
    
    # Display input SP
    st.subheader("Input Stored Procedure")
    st.code(sp_sql, language="sql")

    # Button to convert
    if st.button("Generate DBT Model"):
        with st.spinner("Converting..."):
            # Prompt for GPT
            prompt = f"""
You are an expert in SQL Server and Snowflake DBT modeling.

Convert the following SQL Server stored procedure into a DBT model for Snowflake.
- Remove SQL Server specific syntax (like variables, BEGIN/END, IF EXISTS, etc.)
- Convert temp tables to CTEs if necessary
- Ensure the final query is compatible with Snowflake
- Wrap it as a select statement suitable for a DBT model

Stored Procedure:
{sp_sql}

Return only the DBT model SQL. No explanations.
"""
            # Call OpenAI API
            response = openai.chat.completions.create(
                model="gpt-4o",
                messages=[{"role": "user", "content": prompt}],
                temperature=0
            )
            dbt_sql = response.choices[0].message.content.strip()

            # Display output
            st.subheader("Generated DBT Model (Snowflake)")
            st.code(dbt_sql, language="sql")

            # Option to download
            st.download_button(
                label="Download DBT Model",
                data=dbt_sql,
                file_name=f"{model_name}.sql",
                mime="text/sql"
            )