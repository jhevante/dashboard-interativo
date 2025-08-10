import pandas as pd
import plotly.express as px

# Baixar dataset público
url = "https://people.sc.fsu.edu/~jburkardt/data/csv/hw_200.csv"
df = pd.read_csv(url)
df.columns = ["Altura", "Peso"]

fig = px.scatter(df, x="Altura", y="Peso", title="Relação Altura x Peso")
fig.show()