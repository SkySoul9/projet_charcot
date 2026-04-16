import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


df = pd.read_csv('CHU_prepared_ALSFRS-R_sequences.csv',usecols=["ID_PATIENT","TIMESTAMP","VALUE"])
# print(df.head())

print(type(df))

fig = go.Figure()
fig.add_trace(go.Scatter(
        x=df["TIMESTAMP"],
        y=df["VALUE"],
        mode="lines+markers",
        ))

fig.update_layout(
    title="Evolution dans le temps de la maladie chez les patients d'apres ALSFRS-R",
    xaxis_title="Nombre de jours post-1er rendez-vous",
    yaxis_title="Indice calculé par l'ALSFRS-R"
    )
fig.show()