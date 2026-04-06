import randfacts

def start_scrolling(canvas, root, speed=2, delay=20):
    """
    canvas → A ctk.CTkCanvas (not a label)
    root   → main window
    speed  → pixels to move per frame (1 or 2 is best)
    delay  → ms between frames (16ms = 60fps, 20ms = 50fps)
    """
    
    # Get a random fact
    fact = "⚠️ FACT: " + randfacts.get_fact()

    # Custom font setup
    # Instead of using a CTkFont object, we pass the font details directly.
    text_id = canvas.create_text(
        1000, 25, 
        text=fact, 
        fill="white", 
        font=("Digital-7", 50), # <--- Change font and size here
        anchor="w"
    )
    

    def animate():
        # Move the text 'speed' pixels to the left, 0 pixels down
        canvas.move(text_id, -speed, 0)
        
        # Get current position
        x1, y1, x2, y2 = canvas.bbox(text_id)
        
        # If the end of the text (x2) has left the screen (x < 0)
        # Reset it to the right side
        if x2 < 0:
            canvas.coords(text_id, canvas.winfo_width(), 25)
            # Optional: Get a NEW fact when the old one finishes
            new_fact = "⚠️ FACT: " + randfacts.get_fact()
            canvas.itemconfig(text_id, text=new_fact)

        root.after(delay, animate)

    animate()