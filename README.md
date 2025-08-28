# sql-servertoDBT

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```






Before running the app, set your OpenAI API key as an environment variable:

For bash:
```bash
export OPENAI_API_KEY=your_openai_api_key_here
```

For PowerShell:
```powershell
$env:OPENAI_API_KEY="your_openai_api_key_here"
```

Then run the Streamlit app:

```bash
streamlit run main.py
```
## Usage
### App Usage

1. Upload a SQL Server stored procedure file using the file uploader.
2. Enter your desired DBT model name.
3. Click on "Generate DBT Model". The app will generate a DBT model file from your input.
4. Download the generated DBT model file using the provided download button.

A sample input file is provided in the `data` folder (`input_stored_procedure.sql`). The generated output DBT model is also available in the `data` folder (`out_dbt_model.sql`).

---