import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from PySide6.QtWidgets import *

df = pd.read_csv('CHU_prepared_ALSFRS-R_sequences.csv',usecols=["ID_PATIENT","TIMESTAMP","VALUE"])
# print(df.head())
dfwp = pd.read_csv('CHU_ALSFRS-R_filtered_workflows_partitions.csv')
#On veut recupe les colonnes en fonctionne de chaque moyen de répartition
#Soit on découpe cahque colonnes  du fichier dans de nouveaux fichier
#soit on fait un menu de selection du type de test(colonnes) et on affiche les groupes en fonciton de ca
# ListWorkflow = dfwp.columns.tolist()
# QListofWF = QListWidgetItem("ID_PATIENT",ListWorkflow)
text = dfwp["CF10_WSD_SPEC_3"]
# print(text.max())
print(text)

# QListofWF.currentRowChanged.connect(lambda: print(QListofWF.currentItem().text()))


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
# fig.show()