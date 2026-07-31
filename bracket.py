import tkinter as tk

import tkinter as tk

def draw_bracket(phases):
    cell_width = 120
    cell_height = 40
    h_spacing = 100
    v_spacing = 20

    num_rounds = len(phases)
    max_matches = len(phases[0])
    canvas_height = max_matches * (cell_height + v_spacing)
    canvas_width = num_rounds * (cell_width + h_spacing) + 100

    root = tk.Tk()
    root.title("Árvore do Torneio")

    # Frame principal
    main_frame = tk.Frame(root)
    main_frame.pack(fill=tk.BOTH, expand=True)

    # Botão de fechar
    close_btn = tk.Button(main_frame, text="Fechar", command=root.destroy, bg="#f55", fg="white")
    close_btn.pack(pady=5)

    # Frame com canvas e scrollbars
    frame = tk.Frame(main_frame)
    frame.pack(fill=tk.BOTH, expand=True)

    canvas = tk.Canvas(frame, bg="white", width=800, height=600, scrollregion=(0, 0, canvas_width, canvas_height))
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    vsb = tk.Scrollbar(frame, orient=tk.VERTICAL, command=canvas.yview)
    vsb.pack(side=tk.RIGHT, fill=tk.Y)
    canvas.configure(yscrollcommand=vsb.set)

    hsb = tk.Scrollbar(main_frame, orient=tk.HORIZONTAL, command=canvas.xview)
    hsb.pack(fill=tk.X)
    canvas.configure(xscrollcommand=hsb.set)

    # Zoom
    zoom_factor = 1.0
    def zoom_key(event):
        nonlocal zoom_factor
        if event.char == '+':
            zoom_factor *= 1.1
        elif event.char == '-' or event.char == '=':
            zoom_factor /= 1.1
        canvas.scale("all", 0, 0, zoom_factor, zoom_factor)
        canvas.configure(scrollregion=canvas.bbox("all"))

    root.bind("<Key>", zoom_key)

    def move_canvas(event):
        if event.keysym == "Up":
            canvas.yview_scroll(-1, "units")
        elif event.keysym == "Down":
            canvas.yview_scroll(1, "units")
        elif event.keysym == "Left":
            canvas.xview_scroll(-1, "units")
        elif event.keysym == "Right":
            canvas.xview_scroll(1, "units")

    root.bind("<Up>", move_canvas)
    root.bind("<Down>", move_canvas)
    root.bind("<Left>", move_canvas)
    root.bind("<Right>", move_canvas)

    # Desenhar caixas e nomes
    positions = {}
    for round_idx, round in enumerate(phases):
        x = 50 + round_idx * (cell_width + h_spacing)
        step = (cell_height + v_spacing) * (2 ** round_idx)

        for i, name in enumerate(round):
            y = step // 2 + i * step
            canvas.create_rectangle(x, y, x + cell_width, y + cell_height, outline="black", tags="all")
            canvas.create_text(x + cell_width / 2, y + cell_height / 2, text=name, font=("Arial", 10), tags="all")
            positions[(round_idx, i)] = (x + cell_width, y + cell_height / 2)

    # Desenhar conexões entre fases
    for round_idx in range(len(phases) - 1):
        for i in range(0, len(phases[round_idx]), 2):
            if (round_idx, i) not in positions or (round_idx, i + 1) not in positions:
                continue

            x1a, y1a = positions[(round_idx, i)]
            x1b, y1b = positions[(round_idx, i + 1)]
            x_middle = x1a + h_spacing / 2
            y_middle = (y1a + y1b) / 2

            canvas.create_line(x1a, y1a, x_middle, y1a, fill="gray", tags="all")
            canvas.create_line(x1b, y1b, x_middle, y1b, fill="gray", tags="all")
            canvas.create_line(x_middle, y1a, x_middle, y1b, fill="gray", tags="all")

            if (round_idx + 1, i // 2) in positions:
                x2, y2 = positions[(round_idx + 1, i // 2)]
                canvas.create_line(x_middle, y_middle, x_middle+50, y_middle, fill="gray", tags="all")

    root.mainloop()









# fases = [
#     ["", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", ""],
#     ["", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", ""],
#     ["", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", ""],
#     ["", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", "","", "", "", ""],
#     ["", "", "", "","", "", "", "","", "", "", "","", "", "", ""],
#     ["Alice", "Bruno", "Carla", "Diego", "Eva", "Fábio", "Gina", "Hugo"],  # Quartas
#     ["", "", "", ""],  # Semis
#     ["", ""],  # Final
#     [""]  # Campeão
# ]

# draw_bracket(fases)
