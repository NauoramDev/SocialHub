import customtkinter as ctk
import json
import pyautogui
import os

os.chdir('./App')

class MyApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configuration de la fenêtre principale
        self.title("SocialHub")
        
        # Placer la fenêtre en bas à droite
        self.width = 300
        self.height = 200

        # Taille de l'écran
        screen_width,screen_height = pyautogui.size()

        # Calcul des coordonnées x et y
        self.x = screen_width - self.width - 170 # Aligné à droite
        self.y = screen_height - self.height - 160 # Aligné en bas

# Définir la géométrie de la fenêtre
        self.geometry(f"{self.width}x{self.height}+{self.x}+{self.y}")
        self.resizable(False,False)
        
        
        # Création du titre
        self.title_label = ctk.CTkLabel(self, text="SocialHub", font=("Arial", 16, "bold"))
        self.title_label.pack(pady=5)
        
        # Création du cadre pour les boutons
        self.button_frame = ctk.CTkFrame(self)  # frame (couleur blanc) -> mettre les boutons
        self.button_frame.pack(pady=10, padx=10, fill="both", expand=True)

        # Faire en sorte que l'app ne bouge pas de sa position initiale
        self.bind('<Configure>', self.lock_position)
        
        # Création des boutons dans une grille
        self.create_buttons()


    
    def open_app(self, app_path):
        """Ouvrir une application / un programme externe

        Args:
            app_path (_type_): Chemin d'accès relatif de l'application 
        """
        self.overrideredirect(True)
        os.system(f"start {app_path}")
        self.overrideredirect(False)


    
    def create_buttons(self):
        """Permet de créer les bouton en fonction des applications installées"""
        with open("./../ressources/social_networks.json", 'r') as file:
            app = json.load(file)
        
        # Placement des boutons dans une grille (2 colonnes, 3 lignes)
        for i, data in enumerate(app):
            row = i // 2  # Calcul de la ligne (0, 1, ou 2)
            col = i % 2   # Calcul de la colonne (0 ou 1)
            button = ctk.CTkButton(self.button_frame, text=data, command=lambda path = app[data] : self.open_app(path))            
            button.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        
        # Rendre les colonnes et les lignes ajustables
        for i in range(3):  # 3 lignes
            self.button_frame.rowconfigure(i, weight=1)
        for j in range(2):  # 2 colonnes
            self.button_frame.columnconfigure(j, weight=1)

    def lock_position(self, event):
        """Permet de bloquer la fenètre à sa position initiale

        Args:
            event (tkinter.Event): _description_
        """
        self.geometry(f"{self.width}x{self.height}+{self.x}+{self.y}")




# Lancement de l'application
if __name__ == "__main__":
    app = MyApp()
    app.mainloop()
