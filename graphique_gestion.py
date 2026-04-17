import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from PySide6 import QtCore
from plotly.graph_objs import Figure
import plotly.graph_objects as go
#Création et gestion des graphique 


def update_plotly_html(fig: Figure, file_path: str):
    #Récupere le graphique fig et le met dans un html file_path 
    html = fig.to_html()
    with open(file_path,'w', encoding="utf-8") as f:
        f.write(html)

def update_browser_contents(fig: Figure, file_path: str):
    #Retourne l'url du fichier écrit dans update_plotly_html
    update_plotly_html(fig,file_path)
    url = QtCore.QUrl.fromLocalFile(file_path)
    return url  
        
def GraphAllPatient(file_path: str): #file_path : chemin du fichier html a créer
    # Crée un graphique a partir du dataframe 
    # Retourne l'url du fichier HTML contenant le graphique

    df = readDF_ALSFRS()
    fig = px.line(
        df,
        x='TIMESTAMP',y='VALUE',
        title="Evolution dans le temps de la maladie chez les patients d'apres ALSFRS-R",
        labels={"TIMESTAMP":"Nombre de jours post-1er rendez-vous","VALUE": "Indice calculé par l'ALSFRS-R"},
        color="ID_PATIENT",
        range_x=[0,3000],
        range_y=[0,48],
        facet_col_wrap=3

    )
    url = update_browser_contents(fig,file_path)
    return url

def showGroupesSelected(actuel,file_path):#Actuel : nom workflow selectionné
    groupe = actuel.data()
    dfwp = readDFWP(groupe)
    dfALSFRS = readDF_ALSFRS()
    df = pd.merge(dfALSFRS,dfwp,on="ID_PATIENT")

    fig = px.line(
        df,
        x='TIMESTAMP',y='VALUE',
        color=groupe,
        line_group="ID_PATIENT",
        title="Evolution de la maladie chez les patients par groupe grâce au workflow"+actuel.data(),
        labels={"TIMESTAMP":"Nombre de jours post-1er rendez-vous","VALUE": "Indice calculé par l'ALSFRS-R"},
        range_x=[0,3000],
        range_y=[0,50],
        mode="lines+markers"
        )
    url = update_browser_contents(fig,file_path)
    return url

            
def readDF_ALSFRS():
    # Convertit un fichier csv en dataframe
    df = pd.read_csv('CHU_prepared_ALSFRS-R_sequences.csv',usecols=["ID_PATIENT","TIMESTAMP","VALUE"])
    return df

def readDFWP(actuel):
    # Convertit un fichier csv en dataframe
    df = pd.read_csv('CHU_ALSFRS-R_filtered_workflows_partitions.csv',usecols =["ID_PATIENT",actuel])
    return df
