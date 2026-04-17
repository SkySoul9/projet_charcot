import plotly.express as px
import os
import pandas as pd
import PySide6  # version 6.9.1
from PySide6 import QtWidgets, QtCore, QtGui, QtWebEngineWidgets

class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.main_widget = QtWidgets.QFrame()
        self.main_layout = QtWidgets.QVBoxLayout()  # could be whatever layout you want

        self.file_path = os.path.join(os.getcwd(), "plot.html")   # saves Plotly figure as "plot.html"
        self.browser = QtWebEngineWidgets.QWebEngineView()
        self.update_plotly_figure()

        self.main_widget.setLayout(self.main_layout)
        self.setCentralWidget(self.main_widget)

        self.setWindowTitle("Plotly in Qt Offline")

        #Ajout d'élément 
        self.my_label = QtWidgets.QLabel("<h1> Bientôt des graphes vont s'afficher ici</h1>",self.main_widget)
        self.button1 = QtWidgets.QPushButton("Je suis un bouton",self.main_widget)

        #Ajouter un layout
        
        self.main_layout.addWidget(self.my_label)
        self.main_layout.addWidget(self.button1)


    
    def update_plotly_html(self, fig: Figure):
        html = fig.to_html()
        with open(self.file_path, "w", encoding="utf-8") as f:
            f.write(html)
    
    def update_browser_contents(self, fig: Figure):
        self.update_plotly_html(fig)
        url = QtCore.QUrl.fromLocalFile(self.file_path)
        self.browser.load(url)  # this is where the magic happens
    
    def update_plotly_figure(self):
        df = pd.read_csv('CHU_prepared_ALSFRS-R_sequences.csv',usecols=["ID_PATIENT","TIMESTAMP","VALUE"])
        fig = px.scatter(df, x="TIMESTAMP", y="VALUE", color="ID_PATIENT")
        fig = fig.update_layout(title="Sepal Length vs Petal Length", xaxis_title="Sepal Length", yaxis_title="Petal Length")
        self.update_browser_contents(fig)

    

if __name__ == "__main__":
    app = QtWidgets.QApplication([])

    widget = MainWindow()
    widget.show()

    exit(app.exec())