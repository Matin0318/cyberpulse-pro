import customtkinter as ctk
from cyberpulse.core import CyberPulseEngine

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class CyberPulseApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("CyberPulse Pro - Advanced System Telemetry")
        self.geometry("950x650")
        self.resizable(False, False)

        self.engine = CyberPulseEngine()

        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0, fg_color="#08080f")
        self.sidebar.pack(side="left", fill="y")

        self.logo = ctk.CTkLabel(self.sidebar, text="⚡ CyberPulse", font=ctk.CTkFont(size=22, weight="bold"), text_color="#00ff66")
        self.logo.pack(pady=40, padx=20)

        self.lbl_status = ctk.CTkLabel(self.sidebar, text="● SYSTEM LIVE", font=ctk.CTkFont(size=12, weight="bold"), text_color="#00ffcc")
        self.lbl_status.pack(pady=10)

        self.main = ctk.CTkFrame(self, corner_radius=12, fg_color="#0e0e1a")
        self.main.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        self.header = ctk.CTkLabel(self.main, text="Real-time Hardware Telemetry Dashboard", font=ctk.CTkFont(size=18, weight="bold"), text_color="#ffffff")
        self.header.pack(pady=(20, 15))

        self.metrics_frame = ctk.CTkFrame(self.main, fg_color="transparent")
        self.metrics_frame.pack(fill="both", expand=True, padx=20, pady=10)

        self.cpu_card = ctk.CTkFrame(self.metrics_frame, fg_color="#141426", corner_radius=10)
        self.cpu_card.pack(fill="x", pady=10)
        self.cpu_label = ctk.CTkLabel(self.cpu_card, text="CPU Usage: calculating...", font=ctk.CTkFont(size=15), text_color="#00ff66")
        self.cpu_label.pack(anchor="w", padx=20, pady=15)

        self.ram_card = ctk.CTkFrame(self.metrics_frame, fg_color="#141426", corner_radius=10)
        self.ram_card.pack(fill="x", pady=10)
        self.ram_label = ctk.CTkLabel(self.ram_card, text="RAM Usage: calculating...", font=ctk.CTkFont(size=15), text_color="#00ffcc")
        self.ram_label.pack(anchor="w", padx=20, pady=15)

        self.disk_card = ctk.CTkFrame(self.metrics_frame, fg_color="#141426", corner_radius=10)
        self.disk_card.pack(fill="x", pady=10)
        self.disk_label = ctk.CTkLabel(self.disk_card, text="Disk Usage: calculating...", font=ctk.CTkFont(size=15), text_color="#ff00ff")
        self.disk_label.pack(anchor="w", padx=20, pady=15)

        self.info_label = ctk.CTkLabel(self.main, text="Host: Loading... | OS: Loading...", font=ctk.CTkFont(size=12), text_color="gray60")
        self.info_label.pack(pady=15)

        self.update_stats()

    def update_stats(self):
        stats = self.engine.get_system_stats()
        self.cpu_label.configure(text=f"💻 CPU Usage: {stats['cpu_percent']}%")
        self.ram_label.configure(text=f"🧠 RAM Usage: {stats['ram_percent']}% ({stats['ram_used_gb']} GB / {stats['ram_total_gb']} GB)")
        self.disk_label.configure(text=f"💾 Disk Usage: {stats['disk_percent']}% ({stats['disk_used_gb']} GB / {stats['disk_total_gb']} GB)")
        self.info_label.configure(text=f"Host: {stats['hostname']}  |  Platform: {stats['platform']}")
        self.after(2000, self.update_stats)

if __name__ == "__main__":
    app = CyberPulseApp()
    app.mainloop()
