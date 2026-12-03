import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

root = ctk.CTk()

root.title("System Monitor")
root.geometry("1300x700")

sidebar = ctk.CTkFrame(root, corner_radius=10, width=250,fg_color="#232325")
sidebar.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

mainFrame = ctk.CTkFrame(root, corner_radius=10, fg_color="#232325")
mainFrame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

#sidebar

sidebarTitle = ctk.CTkLabel(sidebar, text="System Monitor", font=ctk.CTkFont(size=28, weight="bold"))
sidebarTitle.grid(row=0, padx=10, pady=10)

sidebarDashboard = ctk.CTkButton(sidebar, text="Dashboard", font=ctk.CTkFont(size=18, weight="bold"), height=50)
sidebarDashboard.grid(row=1, padx=10, pady=10, sticky="ew")

sidebarCPU = ctk.CTkButton(sidebar, text="CPU", font=ctk.CTkFont(size=18, weight="bold"), height=50)
sidebarCPU.grid(row=2, padx=10, pady=10, sticky="ew")

sidebarGPU = ctk.CTkButton(sidebar, text="GPU", font=ctk.CTkFont(size=18, weight="bold"), height=50)
sidebarGPU.grid(row=3, padx=10, pady=10, sticky="ew")

sidebarMemory = ctk.CTkButton(sidebar, text="Memory", font=ctk.CTkFont(size=18, weight="bold"), height=50)
sidebarMemory.grid(row=4, padx=10, pady=10, sticky="ew")

sidebarDisk = ctk.CTkButton(sidebar, text="Disk", font=ctk.CTkFont(size=18, weight="bold"), height=50)
sidebarDisk.grid(row=5, padx=10, pady=10, sticky="ew")

sidebarSettings = ctk.CTkButton(sidebar, text="Settings", font=ctk.CTkFont(size=18, weight="bold"), height=50)
sidebarSettings.grid(row=7, padx=10, pady=10, sticky="ew")

# dashboard

dashboardTitle = ctk.CTkLabel(mainFrame, text="Overview", font=ctk.CTkFont(size=28, weight="bold"))
dashboardTitle.grid(row=0, columnspan=4, padx=10, pady=10)

dashboardCPUFrame = ctk.CTkFrame(mainFrame, corner_radius=10, fg_color="#2A2A2C")
dashboardCPUFrame.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

dashboardGPUFrame = ctk.CTkFrame(mainFrame, corner_radius=10, fg_color="#2A2A2C")
dashboardGPUFrame.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")

dashboardMemoryFrame = ctk.CTkFrame(mainFrame, corner_radius=10, fg_color="#2A2A2C")
dashboardMemoryFrame.grid(row=1, column=2, padx=10, pady=10, sticky="nsew")

dashboardDiskFrame = ctk.CTkFrame(mainFrame, corner_radius=10, fg_color="#2A2A2C")
dashboardDiskFrame.grid(row=1, column=3, padx=10, pady=10, sticky="nsew")


root.grid_columnconfigure(1, weight=1)
root.grid_rowconfigure(0, weight=1)

sidebar.grid_columnconfigure(0, weight=1)
sidebar.grid_rowconfigure(6, weight=1)

mainFrame.grid_columnconfigure((0, 1, 2, 3), weight=1)
mainFrame.grid_rowconfigure(1, weight=1)

root.mainloop()