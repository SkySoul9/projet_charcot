#Fichier tests de plotly
import pandas as pd
import plotly.express as px

import plotly.graph_objects as go

from PySide6 import QtCore,QtWidgets, QtGui, QtWebEngineWidgets
import os
import sys
#Selection colonnes utilisé
#fig = px.bar(df,x=nomcolonnes,y=nomcolonne)
#fig.show
# app = Dash(__name__)

class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__(parent=None)
        #Parametres de la fenetre
        
        self.setWindowTitle("Graphiques maladie de charcot")
        self.setGeometry(100,100,500,200)
        #Ajout d'un widget principal pour y ajouter des composants
        self.mainWidget = QtWidgets.QFrame()
        self.mainLayout= QtWidgets.QVBoxLayout()
        
        self.file_path=os.path.join(os.getcwd(),"graph3.html")
        print("path",self.file_path)
        self.browser = QtWebEngineWidgets.QWebEngineView()
        self.update_plotly_figure() #Fonction d'update defini plus bas

        self.mainWidget.setLayout(self.mainLayout)
        self.setCentralWidget(self.mainWidget)
        
        #Ajout d'élément 
        self.my_label = QtWidgets.QLabel("<h1> Bientôt des graphes vont s'afficher ici</h1>",self.mainWidget)
        self.button1 = QtWidgets.QPushButton("Je suis un bouton",self.mainWidget)
        #gestion evenement clique
        self.button1.clicked.connect(self.buttonclicked)

        #Ajouter un layout
        
        self.mainLayout.addWidget(self.my_label)
        self.mainLayout.addWidget(self.button1)
        self.mainLayout.addWidget(self.browser)
        #Gestion et integration plotly

    #fonction d'évenement
    def update_plotly_html(self, fig: Figure):
        html = fig.to_html()
        with open(self.file_path,'w', encoding="utf-8") as f:
            f.write(html)

    def update_browser_contents(self, fig: Figure):
        self.update_plotly_html(fig)
        url = QtCore.QUrl.fromLocalFile(self.file_path)
        self.browser.load(url)  # load necéssite un url absolue

    def update_plotly_figure(self):
        df = pd.read_csv('CHU_prepared_ALSFRS-R_sequences.csv',usecols=["ID_PATIENT","TIMESTAMP","VALUE"])
        fig = px.line(
            df,
            x='TIMESTAMP',y='VALUE',
            title="Evolution dans le temps de la maladie chez les patients d'apres ALSFRS-R",
            labels={"TIMESTAMP":"Nombre de jours post-1er rendez-vous","VALUE": "Indice calculé par l'ALSFRS-R"},
            color="ID_PATIENT",
            range_x=[0,3000]
        )
        self.update_browser_contents(fig)

    def buttonclicked(self):
        self.button1.setText("ARRETE")
        self.button1.setEnabled(False)

    def closeEvent(self,event):
        QtWidgets.QApplication.quit()

        
if __name__ == "__main__":
    app = QtWidgets.QApplication([])

    widget = MainWindow()
    widget.show()

    exit(app.exec())

        # Création du graphique Plotly
        # fig = px.line(
        #     df,
        #     x='TIMESTAMP',y='VALUE',
        #     title="Evolution dans le temps de la maladie chez les patients d'apres ALSFRS-R",
        #     labels={"TIMESTAMP":"Nombre de jours post-1er rendez-vous","VALUE": "Indice calculé par l'ALSFRS-R"},
        #     color="ID_PATIENT",
        #     range_x=[0,3000]
        # )
# app.layout= html.Div([dcc.Graph(figure=fig)])

# app.run()