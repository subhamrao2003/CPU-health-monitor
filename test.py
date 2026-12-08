import tkinter as tk
from tkinter import ttk
import psutil
from plyer import notification
import os


class SystemHealthCheckUI:

    def __init__(self, root):
        self.root = root
        self.root.title("System Health Check")
        self.root.geometry("625x625")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e1e")

        self.alert_shown = False

        # Progress bar styling
        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.style.configure(
            "CPU.Horizontal.TProgressbar",
            troughcolor="#eeeeee",
            background="#00ff00",
            thickness=22
        )

        self.style.configure(
            "RAM.Horizontal.TProgressbar",
            troughcolor="#eeeeee",
            background="#00ff00",
            thickness=22
        )

        self.style.configure(
            "DISK.Horizontal.TProgressbar",
            troughcolor="#eeeeee",
            background="#00ff00",
            thickness=22
        )

        # Title
        tk.Label(
            root,
            text="System Health Monitor",
            font=("Arial", 20, "bold"),
            bg="#1e1e1e",
            fg="#00ffcc"
        ).pack(pady=20)

        # CPU Usage
        self.cpu_label = tk.Label(
            root,
            text="CPU Usage: --%",
            font=("Arial", 17, "bold"),
            bg="#1e1e1e",
            fg="white"
        )
        self.cpu_label.pack(pady=12)

        self.cpu_bar = ttk.Progressbar(
            root,
            length=375,
            maximum=100,
            mode="determinate",
            style="CPU.Horizontal.TProgressbar"
        )
        self.cpu_bar.pack(pady=5)

        # RAM Usage
        self.ram_label = tk.Label(
            root,
            text="RAM Usage: --%",
            font=("Arial", 17, "bold"),
            bg="#1e1e1e",
            fg="white"
        )
        self.ram_label.pack(pady=12)

        self.ram_bar = ttk.Progressbar(
            root,
            length=375,
            maximum=100,
            mode="determinate",
            style="RAM.Horizontal.TProgressbar"
        )
        self.ram_bar.pack(pady=5)

        # Disk Usage
        self.disk_label = tk.Label(
            root,
            text="Disk Usage: --%",
            font=("Arial", 17, "bold"),
            bg="#1e1e1e",
            fg="white"
        )
        self.disk_label.pack(pady=12)

        self.disk_bar = ttk.Progressbar(
            root,
            length=375,
            maximum=100,
            mode="determinate",
            style="DISK.Horizontal.TProgressbar"
        )
        self.disk_bar.pack(pady=5)

        # System Status
        self.status_label = tk.Label(
            root,
            text="Checking system...",
            font=("Arial", 13, "bold"),
            bg="#1e1e1e",
            fg="#00ff99"
        )
        self.status_label.pack(pady=20)

        # Start monitoring
        self.update_status()

    # Determine progress bar color
    def get_color(self, value):

        if value < 50:
            return "#00ff00"

        elif value < 80:
            return "#ffff00"

        else:
            return "#ff0000"

    # Update system information
    def update_status(self):

        # Collect system usage
        cpu_usage = psutil.cpu_percent(interval=None)

        ram_usage = psutil.virtual_memory().percent

        disk_usage = psutil.disk_usage(
            os.path.abspath(os.sep)
        ).percent

        # Update percentage labels
        self.cpu_label.config(
            text=f"CPU Usage: {cpu_usage:.1f}%"
        )

        self.ram_label.config(
            text=f"RAM Usage: {ram_usage:.1f}%"
        )

        self.disk_label.config(
            text=f"Disk Usage: {disk_usage:.1f}%"
        )

        # Update progress bars
        self.cpu_bar["value"] = cpu_usage
        self.ram_bar["value"] = ram_usage
        self.disk_bar["value"] = disk_usage

        # Calculate colors
        color_cpu = self.get_color(cpu_usage)
        color_ram = self.get_color(ram_usage)
        color_disk = self.get_color(disk_usage)

        # Apply colors to progress bars
        self.style.configure(
            "CPU.Horizontal.TProgressbar",
            background=color_cpu
        )

        self.style.configure(
            "RAM.Horizontal.TProgressbar",
            background=color_ram
        )

        self.style.configure(
            "DISK.Horizontal.TProgressbar",
            background=color_disk
        )

        # Check CPU usage and send alert
        if cpu_usage > 80:

            self.status_label.config(
                text="Warning: High CPU Usage!",
                fg="#ff4d4d"
            )

            # Send notification only once per high-usage period
            if not self.alert_shown:

                try:
                    notification.notify(
                        title="High CPU Usage Alert!",
                        message=(
                            f"CPU usage is at {cpu_usage:.1f}%. "
                            "System may slow down."
                        ),
                        timeout=5
                    )

                except Exception as error:
                    print("Notification error:", error)

                self.alert_shown = True

        else:

            self.status_label.config(
                text="System running smoothly",
                fg="#00ff99"
            )

            self.alert_shown = False

        # Schedule next monitoring cycle
        self.root.after(1000, self.update_status)


# Main program
if __name__ == "__main__":

    root = tk.Tk()

    app = SystemHealthCheckUI(root)

    root.mainloop()
