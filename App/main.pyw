import customtkinter as ctk
import json
import pyautogui
from selectedApp import SelectedApp
import browser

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
        
        # Definir la frame header
        self.header = ctk.CTkFrame(self)
        self.header.columnconfigure(1, weight=2) # Pour le titre
        self.header.columnconfigure(2, weight=1) # Pour le bouton
        self.header.pack(padx = 10, fill = "x", expand = True)
        
        # Création du titre
        self.title_label = ctk.CTkLabel(self.header, text="SocialHub", font=("Arial", 20, "bold"))
        self.title_label.grid(column = 1, row = 0, padx=10, pady=10)

        self.btn_change = ctk.CTkButton(self.header, text="Change", width=35, command=self.open_selected_app)
        self.btn_change.grid(column = 2, row = 0)
        
        # Création du cadre pour les boutons
        self.button_frame = ctk.CTkFrame(self) 
        self.button_frame.pack(pady=10, padx=10, fill="both", expand=True)

        # Faire en sorte que l'app ne bouge pas de sa position initiale
        self.bind('<Configure>', self.lock_position)
        
        # Création des boutons dans une grille
        self.create_buttons()


    
    def open_app(self, name,app_path):
        """Ouvrir une application / un programme externe

        Args:
            app_path (_type_): Chemin d'accès relatif de l'application 
        """
        
        app = browser.Browser_Socialhub(app_path)
        self.withdraw()
        app.show()
        browser.application.exec()
        self.deiconify()



    
    def create_buttons(self):
        """Permet de créer les bouton en fonction des applications installées"""
        with open("./../ressources/social_networks.json", 'r') as file:
            app = json.load(file)
        
        # Placement des boutons dans une grille (2 colonnes, 3 lignes)
        i = 0 
        for data in app:
            if app[data][1] == True and i < 6:
                row = i // 2  # Calcul de la ligne (0, 1, ou 2)
                col = i % 2   # Calcul de la colonne (0 ou 1)
                button = ctk.CTkButton(self.button_frame, text=data, command=lambda path = app[data][0] : self.open_app(data,path))            
                button.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
                i += 1
        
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
    
    def refresh(self):
        """Permet de rafraîchir la fenêtre et les boutons"""
        
        # Destruction des boutons déjà present
        for widget in self.button_frame.winfo_children():
            widget.destroy()
        
        # ajout des boutons 
        self.create_buttons()
    
    
    
    def close_window(self):
        """Fermer la fenêtre"""
        self.withdraw()
    
    def open_window(self):
        """Ouvrir la fenêtre"""
        self.deiconify()
    
    def open_selected_app(self):
        self.close_window()
        self.selected_app = SelectedApp()
        self.selected_app.protocol("WM_DELETE_WINDOW", self.on_selected_app_close)
        self.selected_app.on_close_callback = self.on_selected_app_close
        
        self.selected_app.mainloop()
    
    def on_selected_app_close(self):
        self.selected_app.destroy()
        self.refresh()
        self.open_window()
    

# Lancement de l'application
if __name__ == "__main__":
    app = MyApp()
    app.mainloop()
