import pandas as pd
import PyPDF2 
df = pd.read_excel('Tarefa 5.xlsx') 


pdf = PyPDF2.PdfReader(
    open('arquivo.pdf', 'rb')
)

texto = ''
for page in pdf.pages:
    texto += page.extract_text()
    
print(df)
print(texto)