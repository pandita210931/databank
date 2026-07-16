import tkinter as tk
from datetime import datetime, timedelta
from Servicios.bank import Bank
from Servicios.bonus_admin import BonusAdmin
from Modelos.Cuentas.client import Client
from Modelos.Roles.director import Director

director = Director("Laura Espinosa", 1021678463, "Ingeniería", 1, "julilaura")

bonus_admin = BonusAdmin()
global bank
bank = Bank("DataBank", 2980374, clients = [], employees = [], global_transactions= [], logs=[], bonus_admin= bonus_admin)

bank.employees.append(director)

databank_app = tk.Tk()
palabra = tk.StringVar(databank_app) #guardar strings y se mapea a algun lugar de la app
entrada = tk.StringVar(databank_app)

#dimensiones: Anchura por Altura
databank_app.geometry("600x600") 
databank_app.configure(background="#00296b")
#Se pone titulo con el windows manager
tk.Wm.wm_title(databank_app, "DataBank")

global account_types
account_types = ["Ahorros", "Corriente", "Empresarial", "Juvenil"]

def clean_screen():
    for widget in databank_app.winfo_children(): #winfo childern devuelve una lista con todos los widgets hijos de una ventana
        widget.destroy()

def go_to_main_screen():
    clean_screen()

    welcome_title = tk.Label(
        databank_app,
        text="Bienvenido a DataBank",
        font=("Courier", 24, "bold"),
        fg="white",
        bg="#00296b"
    )
    welcome_title.pack(
        fill= tk.BOTH,
        pady=(300, 50)
    )
    
    marker_text = "Ingrese su nombre..."

    data_entry = tk.Entry(
        databank_app,
        fg="gray",
        bg="black",
        font=("Courier", 14),
        justify="center",
        relief="flat"
    )
    data_entry.pack(pady=20, ipady=5)
    data_entry.insert(0, marker_text)

    label_error = tk.Label(databank_app, text="", font=("Courier", 11), fg="red", bg="#00296b")
    label_error.pack(pady=5)

    def into_the_entry (event):
        if data_entry.get() == marker_text: #ejecutar al hacer clic o entrar al campo
            data_entry.delete(0, tk.END) #borra el marcador
            data_entry.config(fg="white") #para simular ello, cambia el texto a blanco

    def out_the_entry(event):
        if data_entry.get() == "":
            data_entry.insert(0, marker_text)
            data_entry.config(fg="gray") #por si se sale, vuelve a aparecer el texto

    #se enlazan los eventos al entry
    data_entry.bind("<FocusIn>", into_the_entry) #detecta cuando se hace clic sobre el cuadro
    data_entry.bind("<FocusOut>", out_the_entry) #detecta cuando se hace clic fuera del cuadro

    def validate_and_continue():
        name = data_entry.get().strip()

        if name == "" or name == marker_text:
            label_error.config(text="Por favor, escribe un nombre válido.")
        else:
            go_to_main_menu(name)

    tk.Button(
        databank_app,
        text="Continuar",
        font=("Courier", 14, "bold"),
        bg="white",
        fg="#00296b",
        command=validate_and_continue, # Llama a la validación
        relief="flat",
        activebackground="#9C9C9C",  
        activeforeground="white"
    ).pack(pady=20, ipadx=15, ipady=7)

def go_to_main_menu(username):
    clean_screen()

    #cargar las imagenes
    global client_img, employee_img #para que la variable sea global, no sólo cuando se ejecute la función
    client_img_1 = tk.PhotoImage(file="client.png")
    employee_img_2 = tk.PhotoImage(file="employee.png")

    client_img = client_img_1.subsample(2, 2)   # Reduce a la mitad
    employee_img = employee_img_2.subsample(2, 2)

    system_title= tk.Label(
        databank_app,
        text=f"¡Hola, {username}!\nSelecciona el rol que ocupas:",
        font=("Courier", 24, "bold"),
        fg="white",
        bg="#00296b"
    )
    system_title.pack(pady=(80,50))

    button_container = tk.Frame(
        databank_app,
        bg = "#00296b"
    )

    button_container.pack(pady=20) #esta es la separación con el título

    tk.Button(
        button_container,
        text= "Cliente",
        image= client_img,
        compound="top", #se pone la imagen encima del texto
        font=("Courier", 16, "bold"),
        bg= "#00296b",
        fg= "white",
        relief="flat",
        activebackground= "#9C9C9C",
        activeforeground= "white",
        command= lambda: process_client_selection(username, bank)
    ).pack(side=tk.LEFT, padx=10, ipadx=10, ipady=8)

    tk.Button(
        button_container,
        text= "Empleado",
        image= employee_img,
        compound="top",
        font=("Courier", 16, "bold"),
        bg= "#00296b",
        fg= "white",
        relief="flat",
        activebackground= "#9C9C9C",
        activeforeground= "white"
    ).pack(side=tk.LEFT, padx=10, ipadx=10, ipady=8)

    tk.Button(
        databank_app,
        text="Cerrar Sesión",
        font=("Courier", 12),
        bg="#d9534f",
        fg="white",
        relief="flat",
        command=go_to_main_screen
    ).pack(pady=(80, 0), ipadx=10, ipady=5)

databank_title = tk.Label( #widget que contiene texto
    databank_app,
    text= "DataBank",
    font = ("Courier", 45, "bold"),
    fg= "white",
    bg="#00296b",
    justify= "center",
    relief="flat"
)
databank_title.pack(
    fill= tk.BOTH,
    pady=(300, 50)
) 

tk.Button(
    databank_app, #donde queremos incrustar
    text="Click para ingresar",
    font=("Courier", 14),
    bg = "white",
    fg="#00296b",
    command= go_to_main_screen,
    relief="flat",
    activebackground="#9C9C9C",  
    activeforeground="white"
).pack(
    pady=(10),
    ipadx= 10,
    ipady= 7   
    # sin expand=True, así el botón tiene tamaño preferido
) #Pack incrusta y empaqueta el boton dentro de nuestra aplicacion

#si ambos tienen las mismas caracteristicas en pack, se dividiran el espacio

def go_to_register_client_screen(username, bank):
    clean_screen()

    tk.Label(
        databank_app,
        text="¡Gracias por querer ser parte de DataBank!",
        font=("Courier", 20, "bold"),
        fg="white",
        bg="#00296b"
    ).pack(pady=30)

    # Mostramos el nombre que ya ingresó en la primera pantalla (fijo, no editable)
    tk.Label(
        databank_app, 
        text=f"Nombre de usuario elegido: {username}", 
        font=("Courier", 12, "italic"), 
        fg="yellow", 
        bg="#00296b"
    ).pack(pady=10)

    tk.Label(
        databank_app, 
        text="Número de DNI o Cédula:", 
        font=("Courier", 12), fg="white", 
        bg="#00296b"
    ).pack(pady=5)

    entry_dni = tk.Entry(
        databank_app, 
        font=("Courier", 12), 
        justify="center"
    )
    entry_dni.pack(pady=5)

    tk.Label(
        databank_app, 
        text="Edad:", 
        font=("Courier", 12), 
        fg="white", 
        bg="#00296b").pack(pady=5)
    entry_age = tk.Entry(
        databank_app, 
        font=("Courier", 12), 
        justify="center"
    )
    entry_age.pack(pady=5)

    tk.Label(
        databank_app, 
        text="Ocupación o Profesión:", 
        font=("Courier", 12), 
        fg="white", 
        bg="#00296b"
    ).pack(pady=5)
    entry_occupation = tk.Entry(
        databank_app, 
        font=("Courier", 12), 
        justify="center"
    )
    entry_occupation.pack(pady=5)


    data_auth_var = tk.IntVar(value=0) # 0 = Desmarcado, 1 = Marcado
    
    auth_checkbox = tk.Checkbutton(
        databank_app,
        text="Autorizo el tratamiento de mis datos personales\ncon tal de hacer funcionar este proyecto",
        variable=data_auth_var,
        onvalue=1,
        offvalue=0, #fuerza a que cuando se desmarque vuelva a valer 0 la checkbox
        font=("Courier", 10),
        fg="white",
        bg="#00296b",
        activebackground="#00296b",
        activeforeground="white",
        selectcolor="#00183f", # Color de fondo del cuadrito interno cuando se marca
        justify="center"
    )
    auth_checkbox.pack(pady=15)

    auth_checkbox.variable = data_auth_var

    label_error = tk.Label(databank_app, text="", font=("Courier", 11), fg="red", bg="#00296b")
    label_error.pack(pady=5)

    def save_new_client():
        dni_text = entry_dni.get().strip()
        age_text = entry_age.get().strip()
        occupation = entry_occupation.get().strip()
    
        if not dni_text or not age_text or not occupation:
            label_error.config(text="Todos los campos son obligatorios. Asegúrese de que no falte alguno.")
            return
        
        if auth_checkbox.variable.get() == 0:
            label_error.config(text="Debe autorizar el tratamiento de datos para continuar.")
            return

        try:
            dni = int(dni_text)
            age = int(age_text)

            new_client = Client(name=username, dni=dni, age=age, profession=occupation)
            new_client.registration_date = datetime.now()
            bank.clients.append(new_client)
            
            print(f"Nuevo objeto Client guardado en el backend para {username}.")

            go_to_client_operations(new_client, bank)

        except ValueError:
            label_error.config(text="DNI y Edad deben ser números válidos.")

    tk.Button(
        databank_app,
        text="Finalizar Registro",
        font=("Courier", 12, "bold"),
        bg="white",
        fg="#00296b",
        command=save_new_client,
        relief="flat",
        activebackground="#9C9C9C",
        activeforeground="white"
    ).pack(pady=20, ipadx=10, ipady=5)

def process_client_selection(username, bank):
    client_found = bank.search.search_client_by_name(username)

    if client_found and not isinstance(client_found, str):
        print(f"Cliente encontrado: {client_found}. Redirigiendo...")
        go_to_client_operations(client_found, bank)
    else:
        print(f"El cliente -{username}- no existe. Espere un momento para ser registrado.")
        go_to_register_client_screen(username, bank)

def build_nav_bar(client_object, bank):
    is_menu_open = False

    sidebar_frame = tk.Frame(
        databank_app, 
        bg="#00183f", 
        width=200, 
        height=600
    )
    sidebar_frame.pack_propagate(False) #evita que cambie de tamaño
    sidebar_frame.place_forget() #para que inicie oculto

    tk.Label(
        sidebar_frame, 
        text="Menú", 
        font=("Courier", 14, "bold"), 
        fg="white", bg="#00183f"
    ).pack(pady=20, padx=10)
    
    menu_item_style = {"font": ("Courier", 11), "fg": "white", "bg": "#00183f", "relief": "flat", "anchor": "w"}
    
    tk.Button(
        sidebar_frame, 
        text="👤 Mis datos", #pongo el emoji porque así es más simple que poner mi propia imagen
        command=lambda: go_to_client_operations(client_object, bank), 
        **menu_item_style
    ).pack(fill="x", padx=15, pady=5)

    tk.Button(
        sidebar_frame, 
        text="⚙️ Mi cuenta", 
        command=lambda: open_my_account_module(client_object, bank), 
        **menu_item_style
    ).pack(fill="x", padx=15, pady=5)

    tk.Button(
        sidebar_frame, 
        text="🕒 Historial", 
        command=lambda: open_history_module(client_object, bank), 
        **menu_item_style
    ).pack(fill="x", padx=15, pady=5)

    tk.Button(
        sidebar_frame, 
        text="📄 Mis solicitudes", 
        command=lambda: open_requests_module(client_object, bank), 
        **menu_item_style
    ).pack(fill="x", padx=15, pady=5)

    #logica para alternar el menu
    def toggle_sidebar():
        nonlocal is_menu_open
        if not is_menu_open:
            top_bar_frame.update_idletasks()
            top_bar_height = top_bar_frame.winfo_height()


            sidebar_frame.place(x=0, y=top_bar_height, width=200, height=databank_app.winfo_height() - top_bar_height)
            sidebar_frame.lift() #trae el menu para que no quede oculto detrás del contenido
            menu_button.config(text="✕", bg="#00183f", fg="white") 
            is_menu_open = True
        else:
            sidebar_frame.place_forget()
            menu_button.config(text="☰", bg="#00296b", fg="white") 
            is_menu_open = False

    top_bar_frame = tk.Frame(
        databank_app, 
        bg="#00296b"
    )
    top_bar_frame.pack(fill="x", side="top", anchor="nw")

    menu_button = tk.Button(
        top_bar_frame,
        text="☰",
        font=("Courier", 18, "bold"),
        bg="#00296b",
        fg="white",
        relief="flat",
        activebackground="#00183f",
        activeforeground="white",
        command=toggle_sidebar
    )
    menu_button.pack(side="left", padx=10, pady=10)

    tk.Button(
        top_bar_frame,
        text="Cerrar Sesión",
        font=("Courier", 11),
        bg="#d9534f",
        fg="white",
        relief="flat",
        activebackground="#c9302c",
        activeforeground="white",
        command=lambda: go_to_main_menu(client_object.name)
    ).pack(pady=20, ipadx=10, ipady=5, side="right")

    databank_label = tk.Label(
        top_bar_frame,
        text="DataBank",
        font=("Courier", 16, "bold"),
        fg="white",
        bg="#00296b",
    )
    databank_label.pack(side="right", padx=20, pady=10)
    databank_label.bind("<Button-1>", lambda event: go_to_client_operations(client_object, bank))

def go_to_client_operations(client_object, bank):
    clean_screen()
    build_nav_bar(client_object, bank)

    global card_img,account_img,credit_img,help_img
    card_img1 = tk.PhotoImage(file="card.png")
    account_img1 = tk.PhotoImage(file="account.png")
    credit_img1 = tk.PhotoImage(file="credit.png")
    help_img1 = tk.PhotoImage(file="help.png")

    card_img = card_img1.subsample(2,2)
    account_img = account_img1.subsample(2,2)
    credit_img = credit_img1.subsample(2,2)
    help_img = help_img1.subsample(2,2)


    tk.Label(
        databank_app,
        text=f"Panel del Cliente: {client_object.name}\nPerfil: {client_object.profession}",
        font=("Courier", 19, "bold"),
        fg="white",
        bg="#00296b"
    ).pack(pady=20, anchor="w") #anchor me ayuda a poner el texto hacia la izquierda

    frame_accounts = tk.LabelFrame(
        databank_app, 
        text=" Mis Productos ", 
        font=("Courier", 17, "bold"), 
        fg="white", 
        bg="#00296b", 
        padx=15, 
        pady=15
    )
    frame_accounts.pack(pady=10, padx=50, fill="x")

    accounts = bank.list_objects.list_accounts_by_client(client_object)
    if not accounts:
        tk.Label(frame_accounts, text="No tienes cuentas registradas.", font=("Courier", 16), fg="yellow", bg="#00296b").pack()
    else:
        for c in accounts:
            # type(c).__name__ dice si es corriente, ahorros o juvenil
            tk.Label(
                frame_accounts, 
                text=f"Cuenta {type(c).__name__} -> Saldo: ${c.get_balance()}", 
                font=("Courier", 11), 
                fg="white", 
                bg="#00296b"
            ).pack(anchor="w", pady=2)

    tk.Label(
        databank_app,
        text="Tus servicios:",
        font=("Courier", 19, "bold"),
        fg="white",
        bg="#00296b"
    ).pack(pady=20, anchor="w") #anchor me ayuda a poner el texto hacia la izquierda

    menu_operations = tk.Frame(databank_app, bg="#00296b")
    menu_operations.pack(pady=30)

    options_style = {
        "font": ("Courier", 13, "bold"),
        "bg": "white",
        "fg": "#00296b",
        "relief": "flat",
        "activebackground": "#9C9C9C",
        "activeforeground": "white"
    }

    tk.Button(
        menu_operations,
        text="\nCuentas",
        command=lambda: open_account_module(client_object, bank),
        image=account_img,
        compound="top",
        **options_style
    ).pack(side="left", padx=15, ipadx=10, ipady=10)

    tk.Button(
        menu_operations,
        text="\nTarjetas",
        command=lambda: open_cards_module(client_object, bank),
        image=card_img,
        compound="top",
        **options_style
    ).pack(side="left", padx=15, ipadx=10, ipady=10)

    tk.Button(
        menu_operations,
        text="\nCréditos",
        command=lambda: open_credits_module(client_object, bank),
        image=credit_img,
        compound="top",
        **options_style
    ).pack(side="left", padx=15, ipadx=10, ipady=10)

    tk.Button(
        menu_operations,
        text="\nAyuda",
        command=lambda: open_faq_module(client_object, bank),
        image=help_img,
        compound="top",
        **options_style
    ).pack(side="left", padx=15, ipadx=10, ipady=10)

def open_account_module(client_object, bank):
    clean_screen()
    build_nav_bar(client_object, bank)

    content_frame = tk.Frame(databank_app, bg="#00296b")
    content_frame.pack(fill="both", expand=True, padx=50, pady=30)

    accounts = bank.list_objects.list_accounts_by_client(client_object)

    if not accounts:
        tk.Label(
            content_frame, text="No tienes cuentas registradas.",
            font=("Courier", 16), fg="yellow", bg="#00296b"
        ).pack(anchor="w", pady=20)

        global selected_type_var, password_entry, error_label
        selected_type_var = tk.StringVar(value=account_types[0])

        creation_row = tk.Frame(content_frame, bg="#00296b")
        creation_row.pack(anchor="w", pady=15)

        tk.Label(
            creation_row, text="Tipo de cuenta a crear:",
            font=("Courier", 12), fg="white", bg="#00296b"
        ).pack(side="left", padx=(0, 10))

        type_menu = tk.OptionMenu(creation_row, selected_type_var, *account_types)
        type_menu.config(font=("Courier", 11), bg="white", fg="#00296b", relief="flat")
        type_menu.pack(side="left")

        tk.Label(
            content_frame, text="Asigne una contraseña de 4 dígitos:",
            font=("Courier", 12), fg="white", bg="#00296b"
        ).pack(anchor="w", pady=(15, 5))

        password_entry = tk.Entry(content_frame, font=("Courier", 12), show="*", justify="left", width=15) #show="*" es para que no se muestre lo que se escribe
        password_entry.pack(anchor="w", pady=(0, 15), ipady=3)

        error_label = tk.Label(content_frame, text="", font=("Courier", 11), fg="red", bg="#00296b")
        error_label.pack(anchor="w", pady=5)

        def create_account_and_card_gui():
            selected_type = selected_type_var.get()
            password = password_entry.get().strip()

            if not password:
                error_label.config(text="La contraseña es obligatoria.")
                return
            if not password.isdigit() or len(password) != 4:
                error_label.config(text="La contraseña debe ser de exactamente 4 números.")
                return

            try:
                new_account = bank.manage_accounts.create_account(director, client_object, selected_type)
                if not new_account:
                    updated_accounts = bank.list_objects.list_accounts_by_client(client_object)
                    new_account = updated_accounts[-1]
                        
                is_credit = False
                is_debit = True
                
                new_card = bank.manage_cards.create_card(
                    account=new_account,
                    pin=password,
                    credit=is_credit,
                    debit=is_debit
                )

                if not hasattr(new_account, 'cards') or new_account.cards is None:
                    new_account.cards = []
                
                if new_card and new_card not in new_account.cards:
                    new_account.cards.append(new_card)

                show_thank_you_screen(client_object, bank)
            except ValueError as e:
                error_label.config(text=str(e))
            except Exception as e:
                error_label.config(text=f"Error en el proceso: {e}")

        tk.Button(
                content_frame,
                text="Crear cuenta y tarjeta",
                font=("Courier", 12, "bold"),
                bg="white",
                fg="#00296b",
                relief="flat",
                activebackground="#9C9C9C",
                activeforeground="white",
                command=create_account_and_card_gui
        ).pack(anchor="w", pady=15, ipadx=10, ipady=5)
        return

    def create_account_gui():
        selected_type = selected_type_var.get()
        password = password_entry.get().strip() if 'password_entry' in globals() or 'password_entry' in locals() else "1234"
        
        try:
            new_account = bank.manage_accounts.create_account(director, client_object, selected_type)
            if not new_account:
                updated_accounts = bank.list_objects.list_accounts_by_client(client_object)
                new_account = updated_accounts[-1]

            new_card = bank.manage_cards.create_card(
                account=new_account,
                pin=password,
                credit=False,
                debit=True
            )

            if not hasattr(new_account, 'cards') or new_account.cards is None:
                new_account.cards = []
            if new_card and new_card not in new_account.cards:
                new_account.cards.append(new_card)

            show_thank_you_screen(client_object, bank)
        except ValueError as e:
            error_label.config(text=str(e))
        except Exception as e:
            error_label.config(text=f"Error al crear la cuenta: {e}")

        tk.Button(
            content_frame,
            text="Crear cuenta",
            font=("Courier", 12, "bold"),
            bg="white",
            fg="#00296b",
            relief="flat",
            activebackground="#9C9C9C",
            activeforeground="white",
            command=create_account_gui
        ).pack(anchor="w", pady=10, ipadx=10, ipady=5)

        return

    selector_frame = tk.Frame(content_frame, bg="#00296b")
    selector_frame.pack(anchor="w", pady=(0, 20))

    tk.Label(
        selector_frame, text="Selecciona una cuenta:",
        font=("Courier", 13, "bold"), fg="white", bg="#00296b"
    ).pack(side="left", padx=(0, 10))

    def label_for(account):
        number = str(account.account_number)
        return f"{type(account).__name__} - ****{number[-4:]}"

    account_labels = [label_for(a) for a in accounts]
    selected_account_var = tk.StringVar(value=account_labels[0])

    def on_account_change(_):
        render_account_details()

    account_menu = tk.OptionMenu(selector_frame, selected_account_var, *account_labels, command=on_account_change)
    account_menu.config(font=("Courier", 11), bg="white", fg="#00296b", relief="flat")
    account_menu.pack(side="left")

    def open_creation_popup():
        popup = tk.Toplevel(databank_app)
        popup.title("Nueva Cuenta")
        popup.geometry("450x350")
        popup.configure(bg="#00296b")
        popup.resizable(False, False)
        popup.transient(databank_app)
        popup.grab_set()

        popup_frame = tk.Frame(popup, bg="#00296b", padx=30, pady=25)
        popup_frame.pack(fill="both", expand=True)

        tk.Label(
            popup_frame, text="Abrir Nueva Cuenta",
            font=("Courier", 14, "bold"), fg="yellow", bg="#00296b"
        ).pack(anchor="w", pady=(0, 15))

        popup_type_var = tk.StringVar(value=account_types[0])

        type_row = tk.Frame(popup_frame, bg="#00296b")
        type_row.pack(anchor="w", pady=10)

        tk.Label(
            type_row, text="Tipo:",
            font=("Courier", 12), fg="white", bg="#00296b"
        ).pack(side="left", padx=(0, 10))

        popup_menu = tk.OptionMenu(type_row, popup_type_var, *account_types)
        popup_menu.config(font=("Courier", 11), bg="white", fg="#00296b", relief="flat")
        popup_menu.pack(side="left")

        tk.Label(
            popup_frame, text="Asigne contraseña de tarjeta (4 números):",
            font=("Courier", 11), fg="white", bg="#00296b"
        ).pack(anchor="w", pady=(15, 5))

        popup_password_entry = tk.Entry(popup_frame, font=("Courier", 12), show="*", justify="left", width=15)
        popup_password_entry.pack(anchor="w", pady=(0, 10), ipady=3)

        popup_error_label = tk.Label(popup_frame, text="", font=("Courier", 10), fg="red", bg="#00296b")
        popup_error_label.pack(anchor="w", pady=5)

        def execute_creation():
            selected_type = popup_type_var.get()
            password = popup_password_entry.get().strip()

            if not password:
                popup_error_label.config(text="La contraseña es obligatoria.")
                return
            if not password.isdigit() or len(password) != 4:
                popup_error_label.config(text="Debe tener exactamente 4 números.")
                return

            try:
                new_account = bank.manage_accounts.create_account(director, client_object, selected_type)
                if not new_account:
                    updated_accounts = bank.list_objects.list_accounts_by_client(client_object)
                    new_account = updated_accounts[-1]

                new_card = bank.manage_cards.create_card(
                    account=new_account,
                    pin=password,
                    credit=False,
                    debit=True
                )

                if not hasattr(new_account, 'cards') or new_account.cards is None:
                    new_account.cards = []
                if new_card and new_card not in new_account.cards:
                    new_account.cards.append(new_card)

                if not hasattr(client_object, 'requests_history'):
                    client_object.requests_history = []
                
                actual = datetime.now().strftime("%Y-%m-%d %H:%M")
                log = f"[{actual}] Creación de cuenta {selected_type} asignada con Tarjeta Débito."
                client_object.requests_history.append(log)
                
                popup.destroy()
                show_thank_you_screen(client_object, bank)

                popup.destroy() # se cierra la ventana emergente
                show_thank_you_screen(client_object, bank)
            except Exception as e:
                popup_error_label.config(text=f"Error: {e}")

        tk.Button(
            popup_frame,
            text="Crear cuenta",
            font=("Courier", 11, "bold"),
            bg="white", fg="#00296b",
            relief="flat",
            command=execute_creation
        ).pack(anchor="w", pady=15, ipadx=8, ipady=4)

    tk.Button(
        selector_frame, 
        text="➕ Crear cuenta", 
        command=open_creation_popup,
        font=("Courier", 11, "bold"), 
        bg="white", fg="#00296b", 
        relief="flat",
        activebackground="#9C9C9C", activeforeground="white"
    ).pack(side="left")

    details_frame = tk.Frame(content_frame, bg="#00296b")
    details_frame.pack(fill="x", anchor="w")

    balance_visible = {"value": False}
    account_visible = {"value": False}

    def get_selected_account():
        idx = account_labels.index(selected_account_var.get())
        return accounts[idx]

    def toggle_balance():
        balance_visible["value"] = not balance_visible["value"]
        render_account_details()

    def toggle_account_number():
        account_visible["value"] = not account_visible["value"]
        render_account_details()  

    def render_account_details():
        for widget in details_frame.winfo_children():
            widget.destroy()

        account = get_selected_account()
        number = str(account.account_number)

        account_row = tk.Frame(details_frame, bg="#00296b")
        account_row.pack(anchor="w", pady=5)
        
        if account_visible["value"]:
            account_text = f"No.Cuenta: {number}"
            account_btn_text = "Ocultar"
        else:
            account_text = f"No.Cuenta: ****{number[-4:]}"
            account_btn_text = "Click Para ver"

        tk.Label(
            account_row, 
            text=account_text,
            font=("Courier", 14, "bold"), 
            fg="white", 
            bg="#00296b"
        ).pack(anchor="w", padx=(0,15))

        tk.Button(
            account_row, 
            text=account_btn_text, 
            command=toggle_account_number,
            font=("Courier", 10, "bold"), 
            bg="white", fg="#00296b", 
            relief="flat"
        ).pack(side="left")

        balance_row = tk.Frame(details_frame, bg="#00296b")
        balance_row.pack(anchor="w", pady=5)

        if balance_visible["value"]:
            balance_text = f"Saldo: ${account.get_balance():,.2f}"
            button_text = "Ocultar"
        else:
            balance_text = "Saldo: ****"
            button_text = "Click para ver"

        tk.Label(
            balance_row, text=balance_text,
            font=("Courier", 14, "bold"), fg="white", bg="#00296b"
        ).pack(side="left", padx=(0, 15))

        tk.Button(
            balance_row, text=button_text, command=toggle_balance,
            font=("Courier", 10, "bold"), bg="white", fg="#00296b", relief="flat"
        ).pack(side="left")

        tk.Label(
            details_frame, text=f"Tipo: {type(account).__name__}",
            font=("Courier", 14, "bold"), fg="white", bg="#00296b"
        ).pack(anchor="w", pady=5)

        buttons_frame = tk.Frame(details_frame, bg="#00296b")
        buttons_frame.pack(fill="x", pady=25)

        operation_style = {
            "font": ("Courier", 13, "bold"), "bg": "white", "fg": "#00296b",
            "relief": "flat", "activebackground": "#9C9C9C", "activeforeground": "white"
        }

        tk.Button(
            buttons_frame, text="Transferir",
            command=lambda: open_transfer_module(account, client_object, bank),
            **operation_style
        ).pack(fill="x", pady=5, ipady=8)

        tk.Button(
            buttons_frame, text="Retirar",
            command=lambda: open_withdraw_module(account, client_object, bank),
            **operation_style
        ).pack(fill="x", pady=5, ipady=8)

        tk.Button(
            buttons_frame, text="Depositar",
            command=lambda: open_deposit_module(account, client_object, bank),
            **operation_style
        ).pack(fill="x", pady=5, ipady=8)

    render_account_details()

def show_thank_you_screen(client_object, bank):
    clean_screen()

    tk.Label(
        databank_app,
        text="¡Gracias!",
        font=("Courier", 26, "bold"),
        fg="white",
        bg="#00296b"
    ).pack(pady=(150, 20))

    tk.Label(
        databank_app,
        text="Tu cuenta ha sido creada exitosamente.\nVuelve al menú principal para continuar.",
        font=("Courier", 14),
        fg="white",
        bg="#00296b",
        justify="center"
    ).pack(pady=(0, 40))

    tk.Button(
        databank_app,
        text="Volver al panel",
        font=("Courier", 14, "bold"),
        bg="white",
        fg="#00296b",
        relief="flat",
        activebackground="#9C9C9C",
        activeforeground="white",
        command=lambda: go_to_client_operations(client_object, bank)
    ).pack(pady=10, ipadx=15, ipady=7)

def open_transfer_module(account, client_object, bank):
    clean_screen()
    build_nav_bar(client_object, bank)

    content_frame = tk.Frame(databank_app, bg="#00296b")
    content_frame.pack(fill="both", expand=True, padx=50, pady=30)

    origin_number = str(account.account_number)

    tk.Label(
        content_frame,
        text=f"Transferir desde cuenta ****{origin_number[-4:]}",
        font=("Courier", 18, "bold"),
        fg="white", bg="#00296b"
    ).pack(anchor="w", pady=(0, 30))

    tk.Label(
        content_frame, text="Número de cuenta destino:",
        font=("Courier", 12), fg="white", bg="#00296b"
    ).pack(anchor="w", pady=(0, 5))

    destination_entry = tk.Entry(content_frame, font=("Courier", 12), justify="left")
    destination_entry.pack(anchor="w", pady=(0, 20), ipady=5, fill="x")

    tk.Label(
        content_frame, text="Monto a transferir:",
        font=("Courier", 12), fg="white", bg="#00296b"
    ).pack(anchor="w", pady=(0, 5))

    amount_entry = tk.Entry(content_frame, font=("Courier", 12), justify="left")
    amount_entry.pack(anchor="w", pady=(0, 20), ipady=5, fill="x")

    tk.Label(
        content_frame, text="Contraseña de la cuenta (4 dígitos):",
        font=("Courier", 12), fg="white", bg="#00296b"
    ).pack(anchor="w", pady=(0, 5))

    password_entry = tk.Entry(content_frame, font=("Courier", 12), show="*", justify="left")
    password_entry.pack(anchor="w", pady=(0, 20), ipady=5, fill="x")

    error_label = tk.Label(content_frame, text="", font=("Courier", 11), fg="red", bg="#00296b")
    error_label.pack(anchor="w", pady=5)

    def transfer_gui():
        destination_text = destination_entry.get().strip()
        amount_text = amount_entry.get().strip()
        password_text = password_entry.get().strip()

        if not destination_text or not amount_text or not password_text:
            error_label.config(text="Todos los campos son obligatorios.")
            return

        try:
            destination_number = int(destination_text)
            amount = float(amount_text)
        except ValueError:
            error_label.config(text="El número de cuenta y el monto deben ser numéricos.")
            return

        if amount <= 0:
            error_label.config(text="El monto debe ser mayor a 0.")
            return

        if not account.cards:
            error_label.config(text="Esta cuenta no tiene una tarjeta asociada para validar.")
            return
        
        associated_card = account.cards[0] 
        
        if associated_card.get_pin() != password_text:
            error_label.config(text="Contraseña incorrecta. Operación cancelada.")
            return

        destination_account = bank.search.search_account_by_number(destination_number)

        if destination_account is None:
            error_label.config(text="La cuenta destino no existe.")
            return

        if destination_account.account_number == account.account_number:
            error_label.config(text="No puedes transferir a la misma cuenta.")
            return

        try:
            account.transfer(amount, destination_account)
            show_transfer_success_screen(client_object, bank)
        except Exception as e:
            error_label.config(text=f"Error al transferir: {e}")

    tk.Button(
        content_frame,
        text="Transferir",
        font=("Courier", 13, "bold"),
        bg="white", fg="#00296b",
        relief="flat",
        activebackground="#9C9C9C", activeforeground="white",
        command=transfer_gui
    ).pack(anchor="w", pady=10, ipadx=10, ipady=5)

def show_transfer_success_screen(client_object, bank):
    clean_screen()

    tk.Label(
        databank_app,
        text="¡Transferencia exitosa!",
        font=("Courier", 26, "bold"),
        fg="white",
        bg="#00296b"
    ).pack(pady=(150, 20))

    tk.Label(
        databank_app,
        text="Tu transferencia se realizó correctamente.",
        font=("Courier", 14),
        fg="white",
        bg="#00296b",
        justify="center"
    ).pack(pady=(0, 40))

    tk.Button(
        databank_app,
        text="Ver mis cuentas",
        font=("Courier", 14, "bold"),
        bg="white",
        fg="#00296b",
        relief="flat",
        activebackground="#9C9C9C",
        activeforeground="white",
        command=lambda: open_account_module(client_object, bank)
    ).pack(pady=10, ipadx=15, ipady=7)

def open_withdraw_module(account, client_object, bank):
    clean_screen()
    build_nav_bar(client_object, bank)

    content_frame = tk.Frame(databank_app, bg="#00296b")
    content_frame.pack(fill="both", expand=True, padx=50, pady=30)

    number = str(account.account_number)
    tk.Label(content_frame, text=f"Retirar de cuenta ****{number[-4:]}", font=("Courier", 18, "bold"), fg="white", bg="#00296b").pack(anchor="w", pady=(0, 30))

    tk.Label(content_frame, text="Monto a retirar:", font=("Courier", 12), fg="white", bg="#00296b").pack(anchor="w", pady=(0, 5))
    amount_entry = tk.Entry(content_frame, font=("Courier", 12), justify="left")
    amount_entry.pack(anchor="w", pady=(0, 20), ipady=5, fill="x")

    tk.Label(
        content_frame, text="Contraseña de la cuenta (4 dígitos):",
        font=("Courier", 12), fg="white", bg="#00296b"
    ).pack(anchor="w", pady=(0, 5))

    password_entry = tk.Entry(content_frame, font=("Courier", 12), show="*", justify="left")
    password_entry.pack(anchor="w", pady=(0, 20), ipady=5, fill="x")

    error_label = tk.Label(content_frame, text="", font=("Courier", 11), fg="red", bg="#00296b")
    error_label.pack(anchor="w", pady=5)

    def withdraw_gui():
        password_text = password_entry.get().strip()
        amount_text = amount_entry.get().strip()
        if not amount_text:
            error_label.config(text="Por favor, ingrese un monto.")
            return
        try:
            amount = float(amount_text)
        except ValueError:
            error_label.config(text="El monto debe ser un valor numérico.")
            return

        if amount <= 0:
            error_label.config(text="El monto debe ser mayor a 0.")
            return
        
        associated_card = account.cards[0] 
        
        if associated_card.get_pin() != password_text:
            error_label.config(text="Contraseña incorrecta. Operación cancelada.")
            return

        try:
            # Revisa si tu backend usa .withdraw(amount) o similar
            account.withdraw(amount) 
            show_success_screen(client_object, bank, "¡Retiro Exitoso!", "El dinero ha sido debitado de tu cuenta.")
        except Exception as e:
            error_label.config(text=f"Error: {e}")

    tk.Button(content_frame, text="Confirmar Retiro", font=("Courier", 13, "bold"), bg="white", fg="#00296b", relief="flat", command=withdraw_gui).pack(anchor="w", pady=10, ipadx=10, ipady=5)

def open_deposit_module(account, client_object, bank):
    clean_screen()
    build_nav_bar(client_object, bank)

    content_frame = tk.Frame(databank_app, bg="#00296b")
    content_frame.pack(fill="both", expand=True, padx=50, pady=30)

    number = str(account.account_number)
    tk.Label(content_frame, text=f"Depositar en cuenta ****{number[-4:]}", font=("Courier", 18, "bold"), fg="white", bg="#00296b").pack(anchor="w", pady=(0, 30))

    tk.Label(content_frame, text="Monto a depositar:", font=("Courier", 12), fg="white", bg="#00296b").pack(anchor="w", pady=(0, 5))
    amount_entry = tk.Entry(content_frame, font=("Courier", 12), justify="left")
    amount_entry.pack(anchor="w", pady=(0, 20), ipady=5, fill="x")

    tk.Label(
        content_frame, text="Contraseña de la cuenta (4 dígitos):",
        font=("Courier", 12), fg="white", bg="#00296b"
    ).pack(anchor="w", pady=(0, 5))

    password_entry = tk.Entry(content_frame, font=("Courier", 12), show="*", justify="left")
    password_entry.pack(anchor="w", pady=(0, 20), ipady=5, fill="x")

    error_label = tk.Label(content_frame, text="", font=("Courier", 11), fg="red", bg="#00296b")
    error_label.pack(anchor="w", pady=5)

    def deposit_gui():
        password_text = password_entry.get().strip()
        amount_text = amount_entry.get().strip()
        if not amount_text:
            error_label.config(text="Por favor, ingrese un monto.")
            return
        try:
            amount = float(amount_text)
        except ValueError:
            error_label.config(text="El monto debe ser un valor numérico.")
            return

        if amount <= 0:
            error_label.config(text="El monto debe ser mayor a 0.")
            return
        
        associated_card = account.cards[0] 
        
        if associated_card.get_pin() != password_text:
            error_label.config(text="Contraseña incorrecta. Operación cancelada.")
            return

        try:
            # Revisa si tu backend usa .deposit(amount) o .add_balance(amount)
            account.deposit(amount) 
            show_success_screen(client_object, bank, "¡Depósito Exitoso!", "El dinero ha sido abonado a tu cuenta.")
        except Exception as e:
            error_label.config(text=f"Error: {e}")

    tk.Button(content_frame, text="Confirmar Depósito", font=("Courier", 13, "bold"), bg="white", fg="#00296b", relief="flat", command=deposit_gui).pack(anchor="w", pady=10, ipadx=10, ipady=5)

def open_credits_module(client_object, bank):
    clean_screen()
    build_nav_bar(client_object, bank)

    content_frame = tk.Frame(databank_app, bg="#00296b")
    content_frame.pack(fill="both", expand=True, padx=50, pady=30)
    
    if client_object.age < 18:
        tk.Label(
            content_frame, text="Esta función no está disponible para ti, lo sentimos. \nPrueba más de nuestras funciones:",
            font=("Courier", 14, "bold"), fg="yellow", bg="#00296b", justify="center"
        ).pack(pady=(40,20))
        
        tk.Button(
            content_frame, text="Volver al panel principal", font=("Courier", 14, "bold"), bg="white", fg="#00296b", relief="flat",
            command=lambda: go_to_client_operations(client_object, bank)
        ).pack(pady=10, ipadx=15, ipady=7)
        return
    
    tk.Label(content_frame, text="Solicitud de Crédito", font=("Courier", 18, "bold"), fg="white", bg="#00296b").pack(anchor="w", pady=(0, 20))

    tk.Label(content_frame, text="Monto solicitado:", font=("Courier", 12), fg="white", bg="#00296b").pack(anchor="w", pady=(0, 5))
    credit_amount_entry = tk.Entry(content_frame, font=("Courier", 12))
    credit_amount_entry.pack(anchor="w", pady=(0, 15), ipady=3, fill="x")

    tk.Label(content_frame, text="Plazo (meses):", font=("Courier", 12), fg="white", bg="#00296b").pack(anchor="w", pady=(0, 5))
    months_options = ["6", "12", "24", "36"]
    selected_months = tk.StringVar(value=months_options[1])
    months_menu = tk.OptionMenu(content_frame, selected_months, *months_options)
    months_menu.config(font=("Courier", 11), bg="white", fg="#00296b", relief="flat")
    months_menu.pack(anchor="w", pady=(0, 20))

    error_label = tk.Label(content_frame, text="", font=("Courier", 11), fg="red", bg="#00296b")
    error_label.pack(anchor="w", pady=5)

    def request_credit_gui():
        amount_text = credit_amount_entry.get().strip()
        if not amount_text:
            error_label.config(text="Ingrese un monto válido.")
            return
        try:
            amount = float(amount_text)
        except ValueError:
            error_label.config(text="El monto debe ser numérico.")
            return

        if amount < 100000: # Monto mínimo arbitrario
            error_label.config(text="El monto mínimo de crédito es $100,000.")
            return

        # Aquí puedes llamar al método correspondiente de tu backend bank si existe
        # Ejemplo simulado: bank.manage_credits.request_credit(client_object, amount, int(selected_months.get()))
        show_success_screen(client_object, bank, "¡Crédito en Estudio!", f"Tu solicitud por ${amount:,.2f} a {selected_months.get()} meses está siendo evaluada.")

    tk.Button(content_frame, text="Solicitar Crédito", font=("Courier", 13, "bold"), bg="white", fg="#00296b", relief="flat", command=request_credit_gui).pack(anchor="w", pady=10, ipadx=10, ipady=5)

def show_success_screen(client_object, bank, title, message):
    clean_screen()

    tk.Label(databank_app, text=title, font=("Courier", 26, "bold"), fg="white", bg="#00296b").pack(pady=(150, 20))
    tk.Label(databank_app, text=message, font=("Courier", 14), fg="white", bg="#00296b", justify="center").pack(pady=(0, 40))

    tk.Button(
        databank_app, text="Volver al panel", font=("Courier", 14, "bold"), bg="white", fg="#00296b", relief="flat",
        command=lambda: go_to_client_operations(client_object, bank)
    ).pack(pady=10, ipadx=15, ipady=7)

def open_cards_module(client_object, bank):
    clean_screen()
    build_nav_bar(client_object, bank)

    content_frame = tk.Frame(databank_app, bg="#00296b")
    content_frame.pack(fill="both", expand=True, padx=40, pady=30)

    accounts = bank.list_objects.list_accounts_by_client(client_object)

    if not accounts:
        tk.Label(
            content_frame, text="No tienes tarjetas activas.\nCrea una cuenta para asignarte una tarjeta.",
            font=("Courier", 14, "bold"), fg="yellow", bg="#00296b", justify="center"
        ).pack(pady=(40,20))
        
        tk.Button(
            content_frame, text="Volver al panel principal", font=("Courier", 14, "bold"), bg="white", fg="#00296b", relief="flat",
            command=lambda: go_to_client_operations(client_object, bank)
        ).pack(pady=10, ipadx=15, ipady=7)
        return

    main_account = accounts[0]
    has_card = False
    real_card = None

    if hasattr(main_account, 'cards') and main_account.cards:
        real_card = main_account.cards[0]
        has_card = True
        
        card_number = getattr(real_card, 'card_number', "0000000000000000")
        card_cvv = getattr(real_card, 'cvv', "000")
        
        expiration_date = main_account.creation_date + timedelta(days=5*365)
        card_expiration = expiration_date.strftime("%m/%y")
    else:
        card_number = "No asignada"
        card_cvv = "---"
        card_expiration = "MM/YY"

    masked_number = f"**** **** **** {str(card_number)[-4:]}"

    left_container = tk.Frame(content_frame, bg="#00296b")
    left_container.pack(side="left", fill="both", expand=True)

    card_body = tk.Frame(left_container, bg="#00183f", bd=2, relief="solid", width=220, height=360)
    card_body.pack_propagate(False) # forzar tamaño estricto vertical
    card_body.pack(pady=20, anchor="center")

    tk.Label(
        card_body, text="D\nA\nT\nA\nB\nA\nN\nK", font=("Courier", 18, "bold"),
        fg="white", bg="#00183f", justify="center"
    ).pack(side="left", padx=15, pady=20, anchor="n")

    if has_card and real_card and getattr(real_card, "is_blocked", False):
        tk.Label(
            card_body, text="❌ BLOQUEADA", font=("Courier", 12, "bold"),
            fg="red", bg="#00183f"
        ).place(x=85, y=20)

    card_data_frame = tk.Frame(card_body, bg="#00183f")
    card_data_frame.pack(side="bottom", fill="x", padx=10, pady=20)

    tk.Label(
        card_data_frame, text=f"No. Tarjeta:\n{masked_number}", 
        font=("Courier", 11, "bold"), fg="white", bg="#00183f", anchor="w", justify="left"
    ).pack(fill="x", pady=5)

    tk.Label(
        card_data_frame, text=f"CVV: {card_cvv}", 
        font=("Courier", 11), fg="white", bg="#00183f", anchor="w"
    ).pack(fill="x")

    tk.Label(
        card_data_frame, text=f"Vence: {card_expiration}", 
        font=("Courier", 11), fg="white", bg="#00183f", anchor="w"
    ).pack(fill="x", pady=5)

    right_container = tk.Frame(content_frame, bg="#00296b")
    right_container.pack(side="right", fill="both", expand=True)

    action_button_style = {
        "font": ("Courier", 14, "bold"),
        "bg": "white",
        "fg": "#00296b",
        "relief": "flat",
        "activebackground": "#9C9C9C",
        "activeforeground": "white",
        "width": 22
    }

    actions_inner_frame = tk.Frame(right_container, bg="#00296b")
    actions_inner_frame.pack(expand=True)

    def process_renovation(client_object, bank, card_obj):
        if card_obj:
            try:
                bank.manage_cards.block_card(card_obj)
            except Exception as e:
                print(f"Error al renovar tarjeta: {e}")
        show_success_screen(client_object, bank, "Has solicitado la renovación de tu tarjeta", "Te estaremos manteniendo al tanto del proceso.")
        
        if not hasattr(client_object, 'requests_history'):
            client_object.requests_history = []
        actual = datetime.now().strftime("%Y-%m-%d %H:%M")
        client_object.requests_history.append(f"[{actual}] Solicitud de renovación de Tarjeta No. ****{str(card_obj.card_number)[-4:]}")
        
        show_success_screen(client_object, bank, "Has solicitado la renovación de tu tarjeta", "Te estaremos manteniendo al tanto del proceso.")

    def process_blocking(client_object, bank, card_obj):
        if card_obj:
            try:
                bank.manage_cards.block_card(card_obj)
            except Exception as e:
                print(f"Error al bloquear en backend: {e}")
        
        if not hasattr(client_object, 'requests_history'):
            client_object.requests_history = []
        actual = datetime.now().strftime("%Y-%m-%d %H:%M")
        client_object.requests_history.append(f"[{actual}] Bloqueo preventivo de Tarjeta No. ****{str(card_obj.card_number)[-4:]}")
        show_success_screen(client_object, bank, "Has solicitado el bloqueo de tu tarjeta", "Por mensaje te informaremos del proceso.")

    tk.Button(
        actions_inner_frame, text="Solicitar renovación",
        command=lambda: process_renovation(client_object, bank, real_card),
        **action_button_style
    ).pack(pady=15, ipady=8)
    
    tk.Button(
        actions_inner_frame, text="Bloquear tarjeta",
        command=lambda: process_blocking(client_object, bank, real_card),
        **action_button_style
    ).pack(pady=15, ipady=8)   

def open_faq_module(client_object, bank):
    clean_screen()
    build_nav_bar(client_object, bank)

    content_frame = tk.Frame(
        databank_app, 
        bg="#00296b")
    content_frame.pack(fill="both", expand=True, padx=40, pady=20)

    tk.Label(
        content_frame,
        text="Preguntas Frecuentes",
        font=("Courier", 20, "bold"),
        fg="white", bg="#00296b"
    ).pack(anchor="w", pady=(0, 20))

    faq_list = [
        {
            "question": "¿Cómo puedo abrir una cuenta en DataBank?",
            "answer": "Para abrir una cuenta, ingresa tu nombre en la pantalla principal, selecciona 'Crear nueva cuenta', completa tus datos personales y autoriza el tratamiento de datos. ¡El sistema te generará un número de cuenta único al instante!"
        },
        {
            "question": "¿Qué comisiones cobran por transferencias?",
            "answer": "Las transferencias entre cuentas propias o de otros clientes de DataBank son completamente gratuitas. Si excedes el límite transaccional por minuto de tu tipo de cuenta, el sistema podría pausar tus operaciones temporalmente por seguridad."
        },
        {
            "question": "¿Cómo recupero mi contraseña de la tarjeta?",
            "answer": "Por motivos de seguridad, los pines de las tarjetas se asignan durante el proceso de apertura. Si deseas recuperarlo o renovarlo, puedes solicitar una renovación de tarjeta física o contactar al Director de la sucursal."
        }
    ]

  
    def create_accordion_item(parent_frame, question_text, answer_text):
        item_frame = tk.Frame(
            parent_frame, bg="#00183f", 
            bd=1, 
            relief="solid")
        item_frame.pack(fill="x", pady=8, ipady=5)

        header_frame = tk.Frame(item_frame, bg="#00183f")
        header_frame.pack(fill="x", padx=15, pady=5)

        question_label = tk.Label(
            header_frame, 
            text=question_text, 
            font=("Courier", 11, "bold"),
            fg="white", 
            bg="#00183f", 
            anchor="w"
        )
        question_label.pack(side="left", fill="x", expand=True)

        #este label está oculto por defecto, puesto que no es hasta que el cliente da clic que se visibiliza
        answer_label = tk.Label(
            item_frame, 
            text=answer_text, 
            font=("Courier", 10),
            fg="#9C9C9C", 
            bg="#00183f", 
            anchor="w", 
            justify="left",
            wraplength=480  # ajusta la línea para que no se desborde la interfaz
        )

        arrow_button = tk.Button(
            header_frame, 
            text="▼", 
            font=("Courier", 12, "bold"),
            fg="white", 
            bg="#00183f", 
            relief="flat", 
            bd=0,
            activebackground="#00183f", 
            activeforeground="yellow",
            cursor="hand2"
        )

        def toggle_accordion():
            if answer_label.winfo_manager(): 
                answer_label.pack_forget()
                arrow_button.config(text="▼", fg="white")
            else:
                answer_label.pack(fill="x", padx=15, pady=(5, 10), anchor="w")
                arrow_button.config(text="▲", fg="yellow")

        #si se le da clic tanto al texto como al icono funciona
        arrow_button.config(command=toggle_accordion)
        question_label.bind("<Button-1>", lambda event: toggle_accordion()) #<button-1> es el clic izquierdo del mouse

        arrow_button.pack(side="right", padx=5)

    for item in faq_list:
        create_accordion_item(content_frame, item["question"], item["answer"])

def open_my_account_module(client_object, bank):
    clean_screen()
    build_nav_bar(client_object, bank)
    
    content_frame = tk.Frame(databank_app, bg="#00296b")
    content_frame.pack(fill="both", expand=True, padx=50, pady=30)

    tk.Label(
        content_frame, text="Mis Datos Personales",
        font=("Courier", 20, "bold"), fg="white", bg="#00296b"
    ).pack(anchor="w", pady=(0, 25))

    if hasattr(client_object, 'registration_date') and client_object.registration_date:
        formatted_date = client_object.registration_date.strftime("%d/%m/%Y")
    else:
        formatted_date = datetime.now().strftime("%d/%m/%Y")

    profile_card = tk.LabelFrame(
        content_frame, text=" Perfil de Usuario ",
        font=("Courier", 14, "bold"), fg="yellow", bg="#00183f",
        padx=20, pady=20, relief="solid", bd=1
    )
    profile_card.pack(fill="x", pady=10)

    img_container = tk.Frame(profile_card, bg="#00183f")
    img_container.pack(side="left", padx=(10, 15), anchor="n")

    try:
        profile = tk.PhotoImage(file="perfil.png")

        profile_img = profile.subsample(3,3)

        img_label = tk.Label(img_container, image=profile_img, bg="#00183f")
        img_label.image = profile_img # type: ignore
        img_label.pack()

    except Exception as e:
        image_label = tk.Label(
            img_container, 
            text="👤", 
            font=("Courier", 60), 
            fg="white", 
            bg="#00183f"
        )
        image_label.pack()

    info_container = tk.Frame(profile_card, bg="#00183f")
    info_container.pack(side="left", anchor="n")

    user_data_entries = [
        ("Nombre Completo:", client_object.name),
        ("Documento (DNI):", str(client_object.dni)),
        ("Edad Registrada:", f"{client_object.age} años"),
        ("Profesión / Ocupación:", client_object.profession),
        ("Miembro desde:", formatted_date)
    ]

    for label_title, label_value in user_data_entries:
        row_frame = tk.Frame(profile_card, bg="#00183f")
        row_frame.pack(fill="x", pady=6)

        tk.Label(
            row_frame, text=label_title, font=("Courier", 11, "bold"),
            fg="#9C9C9C", bg="#00183f", anchor="w", width=22
        ).pack(side="left")

        tk.Label(
            row_frame, text=label_value, font=("Courier", 12, "bold"),
            fg="white", bg="#00183f", anchor="w"
        ).pack(side="left")

    tk.Button(
        content_frame, text="Volver al panel principal",
        font=("Courier", 12, "bold"), bg="white", fg="#00296b", relief="flat",
        activebackground="#9C9C9C", activeforeground="white",
        command=lambda: go_to_client_operations(client_object, bank)
    ).pack(pady=30, ipadx=12, ipady=6)

def open_history_module(client_object, bank):
    clean_screen()
    build_nav_bar(client_object, bank)

    content_frame = tk.Frame(databank_app, bg="#00296b")
    content_frame.pack(fill="both", expand=True, padx=40, pady=20)

    tk.Label(
        content_frame, text="Historial de Transacciones",
        font=("Courier", 18, "bold"), fg="white", bg="#00296b"
    ).pack(anchor="w", pady=(0, 15))

    accounts = bank.list_objects.list_accounts_by_client(client_object)

    if not accounts:
        tk.Label(
            content_frame, text="No tienes cuentas registradas para ver el historial.",
            font=("Courier", 14, "bold"), fg="yellow", bg="#00296b"
        ).pack(anchor="w", pady=20)

        tk.Button(
            content_frame, text="Volver al panel principal",
            font=("Courier", 12, "bold"), bg="white", fg="#00296b", relief="flat",
            command=lambda: go_to_client_operations(client_object, bank)
        ).pack(pady=20, ipadx=12, ipady=6)
        return
    
    selector_frame = tk.Frame(content_frame, bg="#00296b")
    selector_frame.pack(anchor="w", pady=(0, 15))

    tk.Label(
        selector_frame, text="Selecciona una cuenta:",
        font=("Courier", 12, "bold"), fg="white", bg="#00296b"
    ).pack(side="left", padx=(0, 10))

    def label_for(account_obj):
        num = str(account_obj.account_number)
        return f"{type(account_obj).__name__} - ****{num[-4:]}"

    account_labels = [label_for(a) for a in accounts]
    selected_account_var = tk.StringVar(value=account_labels[0])

    def on_account_change(_):
        render_history_entries()

    account_menu = tk.OptionMenu(selector_frame, selected_account_var, *account_labels, command=on_account_change)
    account_menu.config(font=("Courier", 11), bg="white", fg="#00296b", relief="flat")
    account_menu.pack(side="left")

    history_card = tk.Frame(content_frame, bg="#f5ebe0", bd=1, relief="solid") # Tono arena/beige premium
    history_card.pack(fill="both", expand=True, pady=10)

    canvas = tk.Canvas(history_card, bg="#f5ebe0", highlightthickness=0)
    scrollbar = tk.Scrollbar(history_card, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="#f5ebe0")

    scrollable_frame.bind(
        "<Configure>",
        lambda event: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True, padx=15, pady=15)
    scrollbar.pack(side="right", fill="y")

    def get_selected_account():
        idx = account_labels.index(selected_account_var.get())
        return accounts[idx]

    def render_history_entries():
        for widget in scrollable_frame.winfo_children():
            widget.destroy()

        active_account = get_selected_account()
    
        transactions_list = []
        if hasattr(active_account, 'transactions'):
            transactions_list = active_account.transactions
        elif hasattr(active_account, 'history'):
            transactions_list = active_account.history

        if transactions_list:
            for index, transaction in enumerate(transactions_list):
                row_frame = tk.Frame(scrollable_frame, bg="#f5ebe0")
                row_frame.pack(fill="x", pady=4, anchor="w")

                transaction_text = f"{index + 1}. {str(transaction)}"

                tk.Label(
                    row_frame, text=transaction_text,
                    font=("Courier", 10, "bold"), fg="#00296b", bg="#f5ebe0",
                    anchor="w", justify="left"
                ).pack(side="left")
        else:
            tk.Label(
                scrollable_frame, text="No hay transacciones registradas en esta cuenta.",
                font=("Courier", 11, "italic"), fg="#8b7e74", bg="#f5ebe0"
            ).pack(pady=40, padx=20, anchor="center")

    render_history_entries()

    tk.Button(
        content_frame, text="Volver al panel principal",
        font=("Courier", 12, "bold"), bg="white", fg="#00296b", relief="flat",
        activebackground="#9C9C9C", activeforeground="white",
        command=lambda: go_to_client_operations(client_object, bank)
    ).pack(pady=15, ipadx=12, ipady=6)


    clean_screen()
    build_nav_bar(client_object, bank)

    content_frame = tk.Frame(databank_app, bg="#00296b")
    content_frame.pack(fill="both", expand=True, padx=40, pady=20)

    tk.Label(
        content_frame, text="Historial de Solicitudes",
        font=("Courier", 18, "bold"), fg="white", bg="#00296b"
    ).pack(anchor="w", pady=(0, 15))

    # --- CONTENEDOR ESTILO HISTORIAL (BEIGE PREMIUM) ---
    requests_card = tk.Frame(content_frame, bg="#f5ebe0", bd=1, relief="solid")
    requests_card.pack(fill="both", expand=True, pady=10)

    canvas = tk.Canvas(requests_card, bg="#f5ebe0", highlightthickness=0)
    scrollbar = tk.Scrollbar(requests_card, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="#f5ebe0")

    scrollable_frame.bind(
        "<Configure>",
        lambda event: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True, padx=15, pady=15)
    scrollbar.pack(side="right", fill="y")

    # Extraer las solicitudes guardadas en el cliente
    requests_list = getattr(client_object, 'requests_history', [])

    if requests_list:
        for index, request_text in enumerate(requests_list):
            row_frame = tk.Frame(scrollable_frame, bg="#f5ebe0")
            row_frame.pack(fill="x", pady=4, anchor="w")

            tk.Label(
                row_frame, text=f"{index + 1}. {request_text}",
                font=("Courier", 10, "bold"), fg="#00296b", bg="#f5ebe0",
                anchor="w", justify="left"
            ).pack(side="left")
    else:
        tk.Label(
            scrollable_frame, text="No has realizado ninguna solicitud en esta sesión.",
            font=("Courier", 11, "italic"), fg="#8b7e74", bg="#f5ebe0"
        ).pack(pady=40, padx=20, anchor="center")

    # Botón de Volver
    tk.Button(
        content_frame, text="Volver al panel principal",
        font=("Courier", 12, "bold"), bg="white", fg="#00296b", relief="flat",
        activebackground="#9C9C9C", activeforeground="white",
        command=lambda: go_to_client_operations(client_object, bank)
    ).pack(pady=15, ipadx=12, ipady=6)
    clean_screen()
    build_nav_bar(client_object, bank)

    content_frame = tk.Frame(databank_app, bg="#00296b")
    content_frame.pack(fill="both", expand=True, padx=40, pady=20)

    tk.Label(
        content_frame, text="Historial de Solicitudes",
        font=("Courier", 18, "bold"), fg="white", bg="#00296b"
    ).pack(anchor="w", pady=(0, 15))

    accounts = bank.list_objects.list_accounts_by_client(client_object)

    if not accounts:
        tk.Label(
            content_frame, text="No tienes cuentas registradas para ver solicitudes.",
            font=("Courier", 14, "bold"), fg="yellow", bg="#00296b"
        ).pack(anchor="w", pady=20)

        tk.Button(
            content_frame, text="Volver al panel principal",
            font=("Courier", 12, "bold"), bg="white", fg="#00296b", relief="flat",
            command=lambda: go_to_client_operations(client_object, bank)
        ).pack(pady=20, ipadx=12, ipady=6)
        return
    
    selector_frame = tk.Frame(content_frame, bg="#00296b")
    selector_frame.pack(anchor="w", pady=(0, 15))

    tk.Label(
        selector_frame, text="Selecciona una cuenta:",
        font=("Courier", 12, "bold"), fg="white", bg="#00296b"
    ).pack(side="left", padx=(0, 10))

    def label_for(account_obj):
        num = str(account_obj.account_number)
        return f"{type(account_obj).__name__} - ****{num[-4:]}"

    account_labels = [label_for(a) for a in accounts]
    selected_account_var = tk.StringVar(value=account_labels[0])

    def on_account_change(_):
        render_requests_entries()

    account_menu = tk.OptionMenu(selector_frame, selected_account_var, *account_labels, command=on_account_change)
    account_menu.config(font=("Courier", 11), bg="white", fg="#00296b", relief="flat")
    account_menu.pack(side="left")

    requests_card = tk.Frame(content_frame, bg="#f5ebe0", bd=1, relief="solid")
    requests_card.pack(fill="both", expand=True, pady=10)

    canvas = tk.Canvas(requests_card, bg="#f5ebe0", highlightthickness=0)
    scrollbar = tk.Scrollbar(requests_card, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="#f5ebe0")

    scrollable_frame.bind(
        "<Configure>",
        lambda event: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True, padx=15, pady=15)
    scrollbar.pack(side="right", fill="y")

    def get_selected_account():
        idx = account_labels.index(selected_account_var.get())
        return accounts[idx]

    def render_requests_entries():
        for widget in scrollable_frame.winfo_children():
            widget.destroy()

        active_account = get_selected_account()
    
        all_activities = []
        if hasattr(active_account, 'transactions'):
            all_activities = active_account.transactions
        elif hasattr(active_account, 'history'):
            all_activities = active_account.history

        keywords = ["solicitud", "bloqueo", "desbloqueo", "creacion", "creación", "renovación", "renovacion"]
        requests_list = [
            activity for activity in all_activities 
            if any(key in str(activity).lower() for key in keywords)
        ]

        if requests_list:
            for index, request in enumerate(requests_list):
                row_frame = tk.Frame(scrollable_frame, bg="#f5ebe0")
                row_frame.pack(fill="x", pady=4, anchor="w")

                request_text = f"{index + 1}. {str(request)}"

                tk.Label(
                    row_frame, text=request_text,
                    font=("Courier", 10, "bold"), fg="#00296b", bg="#f5ebe0",
                    anchor="w", justify="left"
                ).pack(side="left")
        else:
            tk.Label(
                scrollable_frame, text="No has realizado ninguna solicitud en esta cuenta.",
                font=("Courier", 11, "italic"), fg="#8b7e74", bg="#f5ebe0"
            ).pack(pady=40, padx=20, anchor="center")

    render_requests_entries()

    tk.Button(
        content_frame, text="Volver al panel principal",
        font=("Courier", 12, "bold"), bg="white", fg="#00296b", relief="flat",
        activebackground="#9C9C9C", activeforeground="white",
        command=lambda: go_to_client_operations(client_object, bank)
    ).pack(pady=15, ipadx=12, ipady=6)

def open_requests_module(client_object, bank):
    clean_screen()
    build_nav_bar(client_object, bank)

    content_frame = tk.Frame(databank_app, bg="#00296b")
    content_frame.pack(fill="both", expand=True, padx=40, pady=20)

    tk.Label(
        content_frame, text="Historial de Solicitudes",
        font=("Courier", 18, "bold"), fg="white", bg="#00296b"
    ).pack(anchor="w", pady=(0, 15))

    # --- CONTENEDOR ESTILO HISTORIAL (BEIGE PREMIUM) ---
    requests_card = tk.Frame(content_frame, bg="#f5ebe0", bd=1, relief="solid")
    requests_card.pack(fill="both", expand=True, pady=10)

    canvas = tk.Canvas(requests_card, bg="#f5ebe0", highlightthickness=0)
    scrollbar = tk.Scrollbar(requests_card, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="#f5ebe0")

    scrollable_frame.bind(
        "<Configure>",
        lambda event: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True, padx=15, pady=15)
    scrollbar.pack(side="right", fill="y")

    # Extraer las solicitudes guardadas en el cliente
    requests_list = getattr(client_object, 'requests_history', [])

    if requests_list:
        for index, request_text in enumerate(requests_list):
            row_frame = tk.Frame(scrollable_frame, bg="#f5ebe0")
            row_frame.pack(fill="x", pady=4, anchor="w")

            tk.Label(
                row_frame, text=f"{index + 1}. {request_text}",
                font=("Courier", 10, "bold"), fg="#00296b", bg="#f5ebe0",
                anchor="w", justify="left"
            ).pack(side="left")
    else:
        tk.Label(
            scrollable_frame, text="No has realizado ninguna solicitud en esta sesión.",
            font=("Courier", 11, "italic"), fg="#8b7e74", bg="#f5ebe0"
        ).pack(pady=40, padx=20, anchor="center")

    # Botón de Volver
    tk.Button(
        content_frame, text="Volver al panel principal",
        font=("Courier", 12, "bold"), bg="white", fg="#00296b", relief="flat",
        activebackground="#9C9C9C", activeforeground="white",
        command=lambda: go_to_client_operations(client_object, bank)
    ).pack(pady=15, ipadx=12, ipady=6)
databank_app.mainloop() #para que se refresque segun las acciones