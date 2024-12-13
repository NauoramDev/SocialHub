import customtkinter as ctk

# Initialisation de l'application
app = ctk.CTk()
app.geometry("400x300")
app.title("Fenêtre Fixe")

# Définir la position initiale
initial_x = 100
initial_y = 100
app.geometry(f"+{initial_x}+{initial_y}")

# Fonction pour verrouiller la position
def lock_position(event):
    app.geometry(f"+{initial_x}+{initial_y}")

# Associer l'événement <Configure> pour vérifier la position
app.bind("<Configure>", lock_position)

# Démarrer l'application
app.mainloop()
