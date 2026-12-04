import customtkinter as ctk
import psutil

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

#gui

root = ctk.CTk()

root.title("System Monitor")
root.geometry("1300x700")

sidebar = ctk.CTkFrame(root, corner_radius=10, width=250,fg_color="#232325")
sidebar.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

mainFrame = ctk.CTkFrame(root, corner_radius=10, fg_color="#232325")
mainFrame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

#funcs

CPU_Percent = ctk.DoubleVar(value=0)
Memory_Percent = ctk.DoubleVar(value=0)

def stat_loop():
    raw_cpu = psutil.cpu_percent(interval=None)
    CPU_Percent.set(raw_cpu/100)
    dashboardCPUPerc.configure(text=f"{raw_cpu}% Usage")

    raw_memory = psutil.virtual_memory()
    Memory_Percent.set(raw_memory.percent/100)
    dashboardMemoryPerc.configure(text=f"{raw_memory.percent}%")
    dashboardMemoryDetail.configure(text=f"{round(raw_memory.used/1000000000, 2)}GB / {round(raw_memory.total/1000000000, 2)}GB in use")

    root.after(400, stat_loop)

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

dashboardCPUTitle = ctk.CTkLabel(dashboardCPUFrame, text="CPU", font=ctk.CTkFont(size=20, weight="bold"))
dashboardCPUTitle.grid(row=0, padx=10, pady=10, sticky="ew")

dashboardCPUPerc = ctk.CTkLabel(dashboardCPUFrame, text="Initialising...", font=ctk.CTkFont(size=16, weight="bold"))
dashboardCPUPerc.grid(row=1, padx=10, pady=10, sticky="ew")

dashboardCPUBar = ctk.CTkProgressBar(dashboardCPUFrame, variable=CPU_Percent, mode="determinate", height=20)
dashboardCPUBar.grid(row=2, padx=10, pady=10, sticky="ew")

dashboardCPUCores = ctk.CTkLabel(dashboardCPUFrame, text="1 Core(s)", font=ctk.CTkFont(size=16, weight="bold"))
dashboardCPUCores.grid(row=3, padx=10, pady=10, sticky="ew")
dashboardCPUCores.configure(text=f"{psutil.cpu_count(logical=False)} Core(s)")

dashboardCPUThreads = ctk.CTkLabel(dashboardCPUFrame, text="1 Core(s)", font=ctk.CTkFont(size=16, weight="bold"))
dashboardCPUThreads.grid(row=4, padx=10, sticky="ew")
dashboardCPUThreads.configure(text=f"{psutil.cpu_count(logical=True)} Thread(s)")


dashboardGPUFrame = ctk.CTkFrame(mainFrame, corner_radius=10, fg_color="#2A2A2C")
dashboardGPUFrame.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")

dashboardGPUTitle = ctk.CTkLabel(dashboardGPUFrame, text="GPU", font=ctk.CTkFont(size=20, weight="bold"))
dashboardGPUTitle.grid(row=0, padx=10, pady=10, sticky="ew")

dashboardMemoryFrame = ctk.CTkFrame(mainFrame, corner_radius=10, fg_color="#2A2A2C")
dashboardMemoryFrame.grid(row=1, column=2, padx=10, pady=10, sticky="nsew")

dashboardMemoryTitle = ctk.CTkLabel(dashboardMemoryFrame, text="Memory", font=ctk.CTkFont(size=20, weight="bold"))
dashboardMemoryTitle.grid(row=0, padx=10, pady=10, sticky="ew")

dashboardMemoryPerc = ctk.CTkLabel(dashboardMemoryFrame, text="Initialising...", font=ctk.CTkFont(size=16, weight="bold"))
dashboardMemoryPerc.grid(row=1, padx=10, pady=10, sticky="ew")

dashboardMemoryBar = ctk.CTkProgressBar(dashboardMemoryFrame, variable=Memory_Percent, mode="determinate", height=20)
dashboardMemoryBar.grid(row=2, padx=10, pady=10, sticky="ew")

dashboardMemoryDetail = ctk.CTkLabel(dashboardMemoryFrame, text="Initialising...", font=ctk.CTkFont(size=15, weight="normal"))
dashboardMemoryDetail.grid(row=3, padx=10, sticky="ew")

dashboardDiskFrame = ctk.CTkFrame(mainFrame, corner_radius=10, fg_color="#2A2A2C")
dashboardDiskFrame.grid(row=1, column=3, padx=10, pady=10, sticky="nsew")

dashboardDiskTitle = ctk.CTkLabel(dashboardDiskFrame, text="Disk", font=ctk.CTkFont(size=20, weight="bold"))
dashboardDiskTitle.grid(row=0, padx=10, pady=10, sticky="ew")


root.grid_columnconfigure(1, weight=1)
root.grid_rowconfigure(0, weight=1)

sidebar.grid_columnconfigure(0, weight=1)
sidebar.grid_rowconfigure(6, weight=1)

mainFrame.grid_columnconfigure((0, 1, 2, 3), weight=1)
mainFrame.grid_rowconfigure(1, weight=1)

dashboardCPUFrame.grid_propagate(False)
dashboardCPUFrame.grid_columnconfigure(0, weight=1)

dashboardGPUFrame.grid_propagate(False)
dashboardGPUFrame.grid_columnconfigure(0, weight=1)

dashboardMemoryFrame.grid_propagate(False)
dashboardMemoryFrame.grid_columnconfigure(0, weight=1)

dashboardDiskFrame.grid_propagate(False)
dashboardDiskFrame.grid_columnconfigure(0, weight=1)

stat_loop()
root.mainloop()