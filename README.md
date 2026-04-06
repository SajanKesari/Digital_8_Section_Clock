# 7-Eleven Digital Clock & Weather Dashboard 🕒

A modern, high-contrast digital clock built with **Python** and **CustomTkinter**. This project was created as a deep-dive into GUI layout management, API integration, and real-time data handling.

## 🚀 Overview
This application mimics the classic digital "segment" aesthetic. It features a real-time ticking clock, a synchronized date display, and a live weather feed updated via the Open-Meteo API. 

The project focuses on **Symmetrical Grid Logic**, ensuring that the day-of-the-week indicators and the sidebar remain perfectly aligned regardless of the font constraints.

## ✨ Features
* **Real-time Clock:** High-precision time tracking using the `datetime` module.
* **Live Weather:** Fetched current temperature data for Surat, Gujarat, every 20 minutes.
* **Smart Highlighting:** Automatically detects the current day and highlights it in **Blue**, while dimming the other days to a dark "off" state.
* **Modern UI:** Built using `CustomTkinter` for a sleek, dark-mode appearance.
* **Error Handling:** Robust `try-except` blocks to manage API timeouts or internet connectivity issues.

## 🛠️ Built With
* **Python 3.x**: Core logic.
* **CustomTkinter**: Modernized UI elements and window management.
* **Requests Library**: Handling HTTP calls to the weather API.
* **JSON**: Data parsing for weather responses.
* **Datetime**: Managing system time and date formatting.

## 📐 Technical Concepts Learned
During the development of this project, I mastered several core Python and GUI concepts:
1.  **Class Inheritance:** Creating a class that inherits from `ctk.CTk`.
2.  **The `.after()` Method:** Mastering non-blocking loops to allow the clock to tick while the app remains responsive.
3.  **Grid Geometry:** Using `columnspan`, `rowspan`, and `uniform` column weighting to create a balanced dashboard.
4.  **String Formatting:** Using `.strftime()` to translate raw time data into readable formats (e.g., `%H:%M:%S`).
5.  **API Integration:** Learning how to request, parse, and display live data from the web using `.json()`.

## ⚙️ Installation & Setup
1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YourUsername/7-Eleven-Clock.git](https://github.com/YourUsername/7-Eleven-Clock.git)
    ```
2.  **Install dependencies:**
    ```bash
    pip install customtkinter requests
    ```
3.  **Important Font Note:** This app is designed to use the **"Digital-7"** font. For the best visual experience, please ensure this font is installed on your operating system.

4.  **Run the application:**
    ```python
    python main.py
    ```

## 📝 Author
* **Sajan Kesari** - *Initial Work & Learning Journey*