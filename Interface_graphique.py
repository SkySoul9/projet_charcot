import pandas as pd
from pandas import test
import plotly.graph_objects as go
from PySide6.QtWidgets import *
# import plotly.express as px

from PySide6 import QtCore, QtGui, QtWebEngineWidgets
from graphique_gestion import GraphAllPatient,showGroupesSelected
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
        self.FP_Graphe_Courbe=os.path.join(os.getcwd(),"Graphique_courbes.html")
        GraphCourbes.triggered.connect(self.AfficherListWorkflow)

        #Ajout d'un label initial
        self.my_label = QLabel("<h1>Sélectionner un graphique</h1>",self.mainWidget)
        #ajout de la liste des workflow
        
        # self.mainLayout.setRowMinimumHeight(0,50)
        # self.mainLayout.setRowStretch(0,50)
        #Ajouter item au layout
        self.mainLayout.addWidget(menuBar,0,0,alignment=QtCore.Qt.AlignTop | QtCore.Qt.AlignLeft)
        self.mainLayout.addWidget(self.my_label,0,1,alignment=QtCore.Qt.AlignTop | QtCore.Qt.AlignLeft)

    
    def showGraphCourbes(self):
        browser = QtWebEngineWidgets.QWebEngineView()
        url = GraphAllPatient(self.FP_Graphe_Courbe)
        browser.load(url)
        self.mainLayout.addWidget(browser,1,0,alignment=QtCore.Qt.AlignVCenter)
    

    
    def AfficherListWorkflow(self):
        self.my_label.setText("")
        self.dfwp = pd.read_csv('CHU_ALSFRS-R_filtered_workflows_partitions.csv')
        ListAllColumn = self.dfwp.columns.tolist()
        ListAllColumn[0] = "Patients non classés" #Utile pour afficher le graphique par défaut
        ListWorkflow = QtCore.QStringListModel()
        ListWorkflow.setStringList(ListAllColumn)
        self.QListOfWF = QListView()
        self.QListOfWF.setModel(ListWorkflow)
        self.QListOfWF.setMinimumHeight(100)
        self.QListOfWF.setMaximumHeight(200)
        self.QListOfWF.uniformItemSizes() 
        #Ecoute du changement de selection dans la liste des workflow
        self.QListOfWF.selectionModel().currentChanged.connect(self.showWorkflowSelected)
        #Ecoute clique sur item de la liste pour désélectionner un workflow

        #add au layout
        self.mainLayout.addWidget(self.QListOfWF,1,1,alignment=QtCore.Qt.AlignTop| QtCore.Qt.AlignLeft)

    
#ce que je veux faire : quand on clique sur un workflow dans la liste, 
# afficher le graphique de ce workflow 
# (en filtrant le dataframe pour n'avoir que les patients de ce workflow) 
# et afficher les courbes des patients de ce workflow



    def showWorkflowSelected(self,actuel,precedent):
        if actuel.data() == "Patients non classés" and actuel.data() != precedent.data():
            self.showGraphCourbes()
        else:
            browser = QtWebEngineWidgets.QWebEngineView()
            url = showGroupesSelected(actuel,self.FP_Graphe_Courbe)
            browser.load(url)
            self.mainLayout.addWidget(browser,1,0,alignment=QtCore.Qt.AlignVCenter)



    def closeEvent(self,event):
        QApplication.quit()
        


        
if __name__ == "__main__":
    app = QApplication([])

    widget = MainWindow()
    widget.show()

    exit(app.exec())