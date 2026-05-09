import tkinter as tk

def on_button_click():
    label.config(text="Bouton cliqué!")

# Création de la fenêtre principale
root = tk.Tk()
root.title("Interface Tkinter")
root.geometry("300x200")

# Création d'un label
label = tk.Label(root, text="Bonjour ! Cliquez sur le bouton.")
label.pack(pady=10)

# Création d'un bouton
button = tk.Button(root, text="Cliquez ici", command=on_button_click)
button.pack(pady=10)

# Lancement de la boucle principale
root.mainloop()
