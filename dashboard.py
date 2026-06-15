import tkinter as tk
from master_hub import MasterHub


class MasterHubDashboard:

    def __init__(self):

        self.hub = MasterHub()

        self.root = tk.Tk()
        self.root.title("MASTER HUB CONTROL CENTER")
        self.root.geometry("900x650")
        self.root.configure(bg="#0F172A")

        self.last_command = "NONE"

        # Title
        tk.Label(
            self.root,
            text="MASTER HUB",
            font=("Arial", 24, "bold"),
            bg="#0F172A",
            fg="#38BDF8"
        ).pack(pady=15)

        # Status Frame
        status_frame = tk.Frame(
            self.root,
            bg="#0F172A"
        )

        status_frame.pack(pady=10)

        # Current State Card
        self.state_card = tk.Label(
            status_frame,
            text="NEUTRAL",
            font=("Arial", 18, "bold"),
            width=15,
            height=2,
            bg="#6B7280",
            fg="white"
        )

        self.state_card.grid(
            row=0,
            column=0,
            padx=20
        )

        # Last Command Card
        self.command_card = tk.Label(
            status_frame,
            text="NONE",
            font=("Arial", 18, "bold"),
            width=15,
            height=2,
            bg="#1E293B",
            fg="white"
        )

        self.command_card.grid(
            row=0,
            column=1,
            padx=20
        )

        # Labels
        tk.Label(
            status_frame,
            text="CURRENT DOMAIN",
            bg="#0F172A",
            fg="white"
        ).grid(row=1, column=0)

        tk.Label(
            status_frame,
            text="LAST COMMAND",
            bg="#0F172A",
            fg="white"
        ).grid(row=1, column=1)

        # Command Input Section
        input_frame = tk.Frame(
            self.root,
            bg="#0F172A"
        )

        input_frame.pack(pady=20)

        self.command_entry = tk.Entry(
            input_frame,
            width=30,
            font=("Arial", 14)
        )

        self.command_entry.grid(
            row=0,
            column=0,
            padx=10
        )

        self.send_button = tk.Button(
            input_frame,
            text="SEND",
            font=("Arial", 12, "bold"),
            bg="#38BDF8",
            command=self.process_command
        )

        self.send_button.grid(
            row=0,
            column=1
        )

        # Available Commands
        self.commands_label = tk.Label(
            self.root,
            text=self.get_commands_text(),
            font=("Arial", 12),
            justify="left",
            bg="#0F172A",
            fg="white"
        )

        self.commands_label.pack(
            pady=10
        )

        # System Log Header
        tk.Label(
            self.root,
            text="SYSTEM LOG",
            font=("Arial", 14, "bold"),
            bg="#0F172A",
            fg="#38BDF8"
        ).pack()

        # Log Box
        self.history_box = tk.Text(
            self.root,
            height=15,
            width=90,
            bg="#1E293B",
            fg="white",
            insertbackground="white"
        )

        self.history_box.pack(
            pady=10
        )

        # Footer
        tk.Label(
            self.root,
            text="MASTER HUB v1.0 | Sprint 5 Day 1",
            bg="#0F172A",
            fg="#94A3B8"
        ).pack(
            pady=5
        )

    def get_commands_text(self):

        if self.hub.current_state == "NEUTRAL":

            return (
                "AVAILABLE COMMANDS\n\n"
                "PUSH  → PYTHON\n"
                "LIFT  → EMBEDDED\n"
                "RIGHT → MOBILE\n"
                "LEFT  → IOT"
            )

        elif self.hub.current_state == "PYTHON":

            return (
                "PYTHON DOMAIN COMMANDS\n\n"
                "OPEN_CALC\n"
                "CLOSE_CALC\n\n"
                "OPEN_NOTEPAD\n"
                "CLOSE_NOTEPAD\n\n"
                "OPEN_YOUTUBE\n"
                "CLOSE_YOUTUBE\n\n"
                "DROP → RETURN TO NEUTRAL"
            )

        elif self.hub.current_state == "EMBEDDED":

            return (
                "EMBEDDED DOMAIN\n\n"
                "No Commands Added Yet\n\n"
                "DROP → RETURN TO NEUTRAL"
            )

        elif self.hub.current_state == "MOBILE":

            return (
                "MOBILE DOMAIN\n\n"
                "No Commands Added Yet\n\n"
                "DROP → RETURN TO NEUTRAL"
            )

        elif self.hub.current_state == "IOT":

            return (
                "IOT DOMAIN\n\n"
                "No Commands Added Yet\n\n"
                "DROP → RETURN TO NEUTRAL"
            )

        return (
            "AVAILABLE COMMANDS\n\n"
            "DROP → RETURN TO NEUTRAL"
        )

    def update_state_color(self):

        colors = {
            "NEUTRAL": "#6B7280",
            "PYTHON": "#22C55E",
            "EMBEDDED": "#F59E0B",
            "MOBILE": "#3B82F6",
            "IOT": "#A855F7"
        }

        self.state_card.config(
            bg=colors.get(
                self.hub.current_state,
                "#6B7280"
            )
        )

    def process_command(self):

        command = self.command_entry.get().strip()

        if not command:
            return

        success, message = self.hub.process_command(
            command
        )

        self.last_command = command.upper()

        self.command_card.config(
            text=self.last_command
        )

        self.state_card.config(
            text=self.hub.current_state
        )

        self.update_state_color()

        self.commands_label.config(
            text=self.get_commands_text()
        )

        prefix = "✓" if success else "✗"

        self.history_box.insert(
            tk.END,
            f"{prefix} {message}\n\n"
        )

        self.history_box.see(tk.END)

        self.command_entry.delete(
            0,
            tk.END
        )

    def run(self):

        self.root.mainloop()