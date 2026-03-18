import customtkinter as ctk
import json
from tkinter import messagebox
import pyautogui



class SelectedApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Selection")
        size_screen = pyautogui.size()
        
        width = 400
        height = 300
        
        x = (size_screen[0] - width) // 2 - 100
        y = (size_screen[1] - height) // 2 - 50
        self.geo = f"{width}x{height}+{x}+{y}"
        
        self.geometry(self.geo)
        self.resizable(False, False)
        self.added = list() 
        self.on_close_callback = None

        # Création d'une frame pour le titre et le bouton "Submit"
        self.header = ctk.CTkFrame(self)
        self.header.pack(pady = 10, padx = 10, fill = "both", expand = True)

        # configuration des colonnes de la frame
        self.header.grid_columnconfigure(1, weight=2)
        self.header.grid_columnconfigure(2, weight=1)

        # Ajout du titre
        self.label = ctk.CTkLabel(self.header, text="Select Shortcuts", font=("Arial", 25, "bold"))
        self.label.grid(row = 0, column = 1, padx=20, pady=20)

        # Ajout du bouton "Submit"
        self.submit_button = ctk.CTkButton(self.header, text="Submit", command=self.submit)
        self.submit_button.grid(row = 0, column = 2)

        # Création de la frame pour les checkbox
        self.frame_checkbox = ctk.CTkFrame(self)
        self.frame_checkbox.pack(pady=10, padx=10, fill="both", expand=True)
        
        # bloquer la position
        self.bind('<Configure>', self.lock_position)

        # Liste des shortcuts ajoutés (à utiliser avec l'app principal)
        
        self.add_checkbox()
    
    def lock_position(self, event):
        self.geometry(self.geo)


    def visibility_checkbox(self, checkbox):
        if checkbox.get():
            if len(self.added) < 6:
                self.added.append(checkbox.cget('text'))
            else:
                messagebox.showerror("Attention", "Vous ne pouvez sélectionner que 6 raccorcis maximum !")
                checkbox.deselect()
        else:
            if checkbox.cget('text') in self.added:
                self.added.remove(checkbox.cget('text'))

    def add_checkbox(self):
        """Permet de créer les bouton en fonction des applications installées"""
        with open("./../ressources/social_networks.json", 'r') as file:
            app = json.load(file)
        

        all_checkbox = dict()
        for name_app in app:
            all_checkbox[name_app] = ctk.CTkCheckBox(
                self.frame_checkbox,
                text=name_app
            )
        
        
        for i, checkbox in enumerate(all_checkbox):
            row = i //3 # Calcule de la ligne (0 à 2)
            column = i % 3 # Calcule de la colonne (0 à 2)

            # Vérifier si elle doit être coché ou pas 
            if app[all_checkbox[checkbox].cget('text')][1] == 1: # L'app est coché
                all_checkbox[checkbox].select()
                self.added.append(checkbox)
            else:
                all_checkbox[checkbox].deselect()
            all_checkbox[checkbox].grid(row=row, column=column, padx=10, pady=10, sticky = "nsew")
        
        # Configuration de command pour chaque checkbox
        for checkbox in all_checkbox:
            all_checkbox[checkbox].configure(command = lambda cb =all_checkbox[checkbox] : self.visibility_checkbox(cb))

        
        
        # Rendre les colonnes et les lignes ajustables
        for i in range(4):  # 3 lignes
            self.frame_checkbox.rowconfigure(i, weight=1)
        for j in range(3):  # 2 colonnes
            self.frame_checkbox.columnconfigure(j, weight=1)
        
        
        
    def close(self):
        """Ferme la fenêtre et appelle le callback de fermeture"""
        if self.on_close_callback:
            self.on_close_callback()  # Appeler le callback
        self.destroy()


    
    def submit(self):

        with open('../ressources/social_networks.json', "r") as f:
            data = json.load(f)
        
        for app in data:
            if app in self.added:
                data[app][1] = 1
            else:
                data[app][1] = 0
        
        with open("../ressources/social_networks.json", "w") as f:
            json.dump(data, f, indent=4)
        
        self.close()
        
        


if __name__ == "__main__":
    root = SelectedApp()
    root.mainloop()