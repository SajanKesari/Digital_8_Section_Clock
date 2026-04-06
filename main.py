import customtkinter as ctk   # For modern GUI (buttons, labels, window)
from datetime import datetime # To get current time & date
import requests               # To fetch weather from internet (API)
from scrolling_text import start_scrolling # To get scrollable text (facts)


# Main App Class (inherits from CTk window)
class DigitalClock(ctk.CTk):

    def __init__(self):
        super().__init__()

        # ==============================
        # 1. WINDOW CONFIGURATION
        # ==============================
        self.title("7-Eleven-Clock")
        self.geometry("950x500")
        self.configure(fg_color="black")


        # ==============================
        # 2. GRID LAYOUT SETUP
        # ==============================
        # Configure 7 columns (for 7 days)
        for i in range(7):
            # 'uniform' ensures every column is exactly 1/7th of the window width
            # This fixes the spacing "drift" between days seen in the screenshot
            self.grid_columnconfigure(i, weight=1, uniform="column") 
        
        # Configure rows (time + sidebar)
        self.rowconfigure(1, weight=1) 
        self.rowconfigure(2, weight=1)

        # ==============================
        # 3. FONT SETUP
        # ==============================
        self.large_font = ctk.CTkFont(family="Digital-7", size=160)
        self.small_font = ctk.CTkFont(family="Digital-7", size=60)


        # ==============================
        # 4. DAY LABELS (SUN-SAT)
        # ==============================
        self.day_widgets = {}
        self.week = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"]
        
        for index, day in enumerate(self.week):
            # sticky="nsew" centers the text perfectly within its 1/7th slice
            day_label = ctk.CTkLabel(self, text=day, font=self.small_font, text_color="#222222")
            day_label.grid(row=0, column=index, sticky="nsew") 
            self.day_widgets[day] = day_label 


        # ==============================
        # 5. MAIN TIME DISPLAY
        # ==============================
        self.time_lbl = ctk.CTkLabel(
            self,
            text="00:00:00",  
            font=self.large_font,
            text_color="red")
        
        # Spanning 5 columns (SUN to THU) ensures the time is centered on the left
        self.time_lbl.grid(row=1, column=0, columnspan=5, rowspan=2, sticky="nsew", padx=30)
        
        # ==============================
        # 6. SIDEBAR (TEMP + DATE)
        # ==============================
        self.temp_label = ctk.CTkLabel(
            self,
            text="--\u00b0C",
            font=self.small_font,
            text_color="red"
        )
        # Sidebar takes the last 2 columns (FRI and SAT) to complete the 7-column grid
        self.temp_label.grid(row=1, column=5, columnspan=2, sticky="s", pady=(10, 0))

        self.date_label = ctk.CTkLabel(
            self,
            text="00/00/00",
            font=self.small_font,
            text_color="red"
        )
        self.date_label.grid(row=2, column=5, columnspan=2, sticky="n", pady=(0, 10))


        # ==============================
        # 7. START FUNCTIONS
        # ==============================
        # 1. Create a Canvas instead of a Label
        self.scroll_canvas = ctk.CTkCanvas(
            self, 
            height=50, 
            bg="black", 
            highlightthickness=0 # Removes the border
        )
        self.scroll_canvas.grid(row=3, column=0, columnspan=7, sticky="ew")
        
        # start scrolling
        start_scrolling(self.scroll_canvas, self)
        
        self.get_live_weather() 
        self.update_clock() 


    # ==================================
    # WEATHER FUNCTION
    # ==================================
    def get_live_weather(self):
        try:
            url = "https://api.open-meteo.com/v1/forecast?latitude=21.17&longitude=72.83&current_weather=true"
            response = requests.get(url, timeout=5)
            data = response.json()

            current_temp = data['current_weather']['temperature']
            self.temp_label.configure(text=f"{int(current_temp)}\u00B0C")
            print(f"Weather Updated: {current_temp}°C")
            
        except Exception as e:
            self.temp_label.configure(text="ERR")
            print(f"Weather sync failed: {e}")
        
        self.after(1200000, self.get_live_weather)


    # ==================================
    # CLOCK UPDATE FUNCTION
    # ==================================
    def update_clock(self):
        now = datetime.now()

        self.time_lbl.configure(text=now.strftime("%H:%M:%S"))
        self.date_label.configure(text=now.strftime("%d/%m/%y"))
        
        today_str = now.strftime("%a").upper()
        
        for day_name, widget in self.day_widgets.items():
            if day_name == today_str:
                widget.configure(text_color="blue") 
            else:
                widget.configure(text_color="#222222")
        
        self.after(1000, self.update_clock)



# ==================================
# RUN APPLICATION
# ==================================
if __name__ == "__main__":
    app = DigitalClock()
    app.mainloop()