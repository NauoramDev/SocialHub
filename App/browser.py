import os
import sys
from PyQt6.QtCore import QUrl
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEngineProfile, QWebEnginePage
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget, QVBoxLayout, QToolBar
from PyQt6.QtGui import QIcon
import pyautogui

# Création d'une instance unique de QApplication
application = QApplication.instance()
if not application:
    application = QApplication(sys.argv)

class Browser_Socialhub(QMainWindow):
    def __init__(self,url):
        super().__init__()

        # Configuration de la fenêtre principale
        self.setWindowTitle(f"Socialhub - {url}")
        w,h = pyautogui.size()
        self.resize(int(w/4),h)

        # Initialiser l'icône de l'application
        self.setWindowIcon(QIcon("../ressources/icons/socialhub.png"))

        # Placer la fenêtre à droite de l'écran
        self.move(0,0)
        
        self.url = url

        # Initialiser le profil utilisateur
        profile = self.setup_profile()

        # Initialiser le moteur web
        self.browser = self.setup_browser(profile)

        # Initialiser la barre de navigation
        nav_bar = self.setup_navigation_bar()

        # 📌 Layout principal
        main_layout = QVBoxLayout()
        main_layout.addWidget(nav_bar)
        main_layout.addWidget(self.browser)
        main_layout.setContentsMargins(0, 0, 0, 0) # Permet de ne pas avoir d'espace entre les éléments
        main_layout.setSpacing(0)

        # 📌 Conteneur principal
        container = QWidget()   
        container.setLayout(main_layout)
        self.setCentralWidget(container)
        
        

        # 🌍 Charger la page de démarrage
        self.browser.setUrl(QUrl(self.url))
        self.browser.reload()

    def setup_profile(self):
        """ Configure un profil persistant pour sauvegarder cookies et sessions. """
        data_path = os.path.expanduser("~/.socialhub_browser_data")  
        os.makedirs(data_path, exist_ok=True)

        profile = QWebEngineProfile("SocialhubProfile", self)
        profile.setPersistentStoragePath(data_path)
        profile.setCachePath(os.path.join(data_path, "cache"))
        profile.setPersistentCookiesPolicy(QWebEngineProfile.PersistentCookiesPolicy.ForcePersistentCookies)

        return profile  

    def setup_browser(self, profile):
        """ Initialise le moteur web avec le profil donné. """
        browser = QWebEngineView()
        page = QWebEnginePage(profile, browser)
        browser.setPage(page)
        return browser

    def setup_navigation_bar(self):
        """ Crée la barre de navigation avec les boutons de contrôle. """
        
        self.nav_bar = QToolBar("Barre de navigation")
        self.nav_bar.setMovable(False)
        self.nav_bar.setFloatable(False)
        self.addToolBar(self.nav_bar)
        
        back_button = QPushButton("←")
        back_button.clicked.connect(self.browser.back)

        forward_button = QPushButton("→")
        forward_button.clicked.connect(self.browser.forward)

        refresh_button = QPushButton("⟳")
        refresh_button.clicked.connect(self.browser.reload)
        
        # Ajout des boutons à la barre de navigation
        self.nav_bar.addWidget(back_button)
        self.nav_bar.addWidget(forward_button)
        self.nav_bar.addWidget(refresh_button)
        
        


if __name__ == "__main__":
    browser = Browser_Socialhub("https://www.instagram.com/")
    browser.show()
    sys.exit(application.exec())
