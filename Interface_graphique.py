import pandas as pd
from pandas import test
import plotly.graph_objects as go
from PySide6.QtWidgets import *
# import plotly.express as px

from PySide6 import QtCore, QtGui, QtWebEngineWidgets
from graphique_gestion import GraphAllPatient
import os
# import sys

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__(parent=None)
        #Parametres de la fenetre
        self.setWindowTitle("Graphiques maladie de charcot")
        self.setGeometry(QStyle.alignedRect(
            QtCore.Qt.LeftToRight,
            QtCore.Qt.AlignCenter,
            self.size(),
            QtGui.QGuiApplication.primaryScreen().availableGeometry(),
        ))
        self.showMaximized()
        #Ajout d'un widget principal pour y ajouter des composants
        self.mainWidget = QFrame()
        self.mainLayout= QGridLayout()

        self.mainWidget.setLayout(self.mainLayout)
        self.setCentralWidget(self.mainWidget)

        #gestion du Menu
        menuBar = QMenuBar()#crée un emplacement de menu
        MenuSelec = menuBar.addMenu("Selection Graphique")
        GraphCourbes = QtGui.QAction("Graphique courbes",self)
        MenuSelec.addAction(GraphCourbes)

        #Action affiche courbe quand menu selected
        self.file_path=os.path.join(os.getcwd(),"Graphique_All_Patient_Courbes.html")
        GraphCourbes.triggered.connect(self.showWorkflowSelected)

        #Ajout d'un label initial
        self.my_label = QLabel("<h1>Sélectionner un graphique</h1>",self.mainWidget)
        #ajout de la liste des workflow
        self.AfficherListWorkflow()
        # self.mainLayout.setRowMinimumHeight(0,50)
        # self.mainLayout.setRowStretch(0,50)
        #Ajouter item au layout
        self.mainLayout.addWidget(menuBar,0,0,alignment=QtCore.Qt.AlignTop | QtCore.Qt.AlignLeft)
        self.mainLayout.addWidget(self.my_label,0,1,alignment=QtCore.Qt.AlignTop | QtCore.Qt.AlignLeft)
        self.mainLayout.addWidget(self.QlistOfWF,1,1,alignment=QtCore.Qt.AlignTop| QtCore.Qt.AlignLeft)
    
    def showGraphCourbes(self,filepath):
        browser = QtWebEngineWidgets.QWebEngineView()
        url = GraphAllPatient(self.file_path)
        browser.load(url)
        self.my_label.setText("")
        self.mainLayout.addWidget(browser,1,0,alignment=QtCore.Qt.AlignVCenter)
    
    def AfficherListWorkflow(self):
        self.dfwp = pd.read_csv('CHU_ALSFRS-R_filtered_workflows_partitions.csv')
        ListWorkflow = QtCore.QStringListModel()
        ListWorkflow.setStringList(self.dfwp.columns.tolist().pop(0))#pop enleve ID_PATIENT
        self.QListOfWF = QListView()
        self.QListOfWF.setModel(ListWorkflow)
        self.QListOfWF.setMinimumHeight(100)
        self.QListOfWF.setMaximumHeight(200)
        #Ecoute du changement de selection dans la liste des workflow
        self.QListOfWF.currentChanged(self.showWorkflowSelected) #fonctionne pas 

#ce que je veux faire : quand on clique sur un workflow dans la liste, 
# afficher le graphique de ce workflow 
# (en filtrant le dataframe pour n'avoir que les patients de ce workflow) 
# et afficher les courbes des patients de ce workflow

    def showWorkflowSelected(self,actuel):
        if actuel is not None:
            #affichage du graphique avec worflow et affichage des groupes
            print("Workflow selectionné : ",actuel.text())
            return actuel.text()
        else:
            #affiche juste le graphique par défaut
            self.showGraphCourbes(self.file_path)
            print("Workflow selectionné : ",actuel.text())
            return "-1" #Aucun workflow selectionné

    def showGroupesSelected(self,actuel):
        ListGroup = self.dfwp[actuel]
        #definir des couleurs par groupes (3 groupes maximum je crois)
        #Mettre chaque patient dans le groupe associer via le csv 
        #afficher les courbes correspondantes
        #donc verifier que les patients de ALFSRS sont bien dans prepared et les associer a leur groupe

    def closeEvent(self,event):
        QApplication.quit()
        


        
if __name__ == "__main__":
    app = QApplication([])

    widget = MainWindow()
    widget.show()

    exit(app.exec())