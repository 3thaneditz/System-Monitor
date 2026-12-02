import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

root = ctk.CTk()

root.title("System Monitor")
root.geometry("1300x700")

sidebar = ctk.CTkFrame(root, width=250,fg_color="#232325")
sidebar.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

mainFrame = ctk.CTkFrame(root, fg_color="#232325")
mainFrame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

#sidebar

sidebarTitle = ctk.CTkLabel(sidebar, text="System Monitor", font=ctk.CTkFont(size=28, weight="bold"))
sidebarTitle.grid(padx=10, pady=10)

sidebarDashboard = ctk.CTkButton(sidebar, text="Dashboard", font=ctk.CTkFont(size=18, weight="bold"))
sidebarDashboard.grid(padx=10, pady=10, sticky="ew")

sidebarCPU = ctk.CTkButton(sidebar, text="CPU", font=ctk.CTkFont(size=18, weight="bold"))
sidebarCPU.grid(padx=10, pady=10, sticky="ew")

sidebarMemory = ctk.CTkButton(sidebar, text="Memory", font=ctk.CTkFont(size=18, weight="bold"))
sidebarMemory.grid(padx=10, pady=10, sticky="ew")

sidebarStorage = ctk.CTkButton(sidebar, text="Storage", font=ctk.CTkFont(size=18, weight="bold"))
sidebarStorage.grid(padx=10, pady=10, sticky="ew")

sidebarSettings = ctk.CTkButton(sidebar, text="Settings", font=ctk.CTkFont(size=18, weight="bold"))
sidebarSettings.grid(padx=10, pady=10, sticky="ew")

root.grid_columnconfigure(1, weight=1)
root.grid_rowconfigure(0, weight=1)
root.mainloop()