import tkinter as tk
from main import app
from menu import print_menu

def run_app():
    """ Lance la fonction app() et affiche la sortie dans la zone de texte """
    output_text.delete("1.0", tk.END)  # Effacer l'ancienne sortie
    try:
        app()  # Exécuter la fonction principale
    except Exception as e:
        output_text.insert(tk.END, f"Erreur : {e}\n")

# Création de la fenêtre principale
root = tk.Tk()
root.title("Interface App")
root.geometry("500x300")

# Zone de texte pour afficher les choix
label_info = tk.Label(root, text="Cliquez sur 'Lancer App' pour commencer", font=("Arial", 12))
label_info.pack(pady=10)

# Bouton pour exécuter app()
button_start = tk.Button(root, text="Lancer App", command=run_app, font=("Arial", 12), bg="green", fg="white")
button_start.pack(pady=5)

# Zone d'affichage des résultats
output_text = tk.Text(root, height=10, wrap="word", font=("Arial", 12))
output_text.pack(pady=10, fill="both", padx=10)

# Bouton pour quitter
button_quit = tk.Button(root, text="Quitter", command=root.quit, font=("Arial", 12), bg="red", fg="white")
button_quit.pack(pady=5)

# Lancer la boucle principale
root.mainloop()