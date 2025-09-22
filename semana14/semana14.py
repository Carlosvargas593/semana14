import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry


class PersonalAgendaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Agenda Personal")
        self.root.geometry("800x600")

        # --- Frames para organizar la interfaz ---
        self.main_frame = ttk.Frame(self.root, padding="10")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        self.input_frame = ttk.LabelFrame(self.main_frame, text="Agregar Nuevo Evento", padding="10")
        self.input_frame.pack(fill=tk.X, pady=(0, 10))

        self.tree_frame = ttk.LabelFrame(self.main_frame, text="Eventos Programados", padding="10")
        self.tree_frame.pack(fill=tk.BOTH, expand=True)

        self.button_frame = ttk.Frame(self.main_frame, padding="10")
        self.button_frame.pack(fill=tk.X, pady=(10, 0))

        # --- Componentes de Entrada de Datos ---
        self.setup_input_widgets()

        # --- Componentes de Visualización de Eventos (TreeView) ---
        self.setup_event_treeview()

        # --- Componentes de Botones de Acción ---
        self.setup_action_buttons()

    def setup_input_widgets(self):
        """Configura los widgets para la entrada de datos."""
        # Fecha
        ttk.Label(self.input_frame, text="Fecha:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.date_entry = DateEntry(self.input_frame, width=12, background='darkblue', foreground='white',
                                    borderwidth=2)
        self.date_entry.grid(row=0, column=1, padx=5, pady=5, sticky=tk.W)

        # Hora
        ttk.Label(self.input_frame, text="Hora (HH:MM):").grid(row=0, column=2, padx=5, pady=5, sticky=tk.W)
        self.time_entry = ttk.Entry(self.input_frame, width=15)
        self.time_entry.grid(row=0, column=3, padx=5, pady=5, sticky=tk.W)

        # Descripción
        ttk.Label(self.input_frame, text="Descripción:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
        self.description_entry = ttk.Entry(self.input_frame, width=50)
        self.description_entry.grid(row=1, column=1, columnspan=3, padx=5, pady=5, sticky=tk.W)

    def setup_event_treeview(self):
        """Configura el TreeView para mostrar la lista de eventos."""
        columns = ("Fecha", "Hora", "Descripción")
        self.tree = ttk.Treeview(self.tree_frame, columns=columns, show="headings")
        self.tree.pack(fill=tk.BOTH, expand=True)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)

        # Barra de desplazamiento
        scrollbar = ttk.Scrollbar(self.tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def setup_action_buttons(self):
        """Configura los botones de acción."""
        # Botón Agregar
        self.add_button = ttk.Button(self.button_frame, text="Agregar Evento", command=self.add_event)
        self.add_button.pack(side=tk.LEFT, padx=5, pady=5)

        # Botón Eliminar
        self.delete_button = ttk.Button(self.button_frame, text="Eliminar Evento Seleccionado",
                                        command=self.delete_event)
        self.delete_button.pack(side=tk.LEFT, padx=5, pady=5)

        # Botón Salir
        self.exit_button = ttk.Button(self.button_frame, text="Salir", command=self.root.destroy)
        self.exit_button.pack(side=tk.RIGHT, padx=5, pady=5)

    def add_event(self):
        """Añade un nuevo evento a la lista."""
        date = self.date_entry.get()
        time = self.time_entry.get()
        description = self.description_entry.get()

        if not date or not time or not description:
            messagebox.showerror("Error", "Todos los campos son obligatorios.")
            return

        self.tree.insert("", tk.END, values=(date, time, description))

        # Limpiar los campos de entrada después de agregar
        self.time_entry.delete(0, tk.END)
        self.description_entry.delete(0, tk.END)

    def delete_event(self):
        """Elimina el evento seleccionado de la lista."""
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Advertencia", "Por favor, selecciona un evento para eliminar.")
            return

        # Diálogo de confirmación
        confirm = messagebox.askyesno("Confirmar Eliminación", "¿Estás seguro de que quieres eliminar este evento?")
        if confirm:
            self.tree.delete(selected_item)


if __name__ == "__main__":
    # Asegúrate de tener la biblioteca tkcalendar instalada:
    # pip install tkcalendar
    root = tk.Tk()
    app = PersonalAgendaApp(root)
    root.mainloop()