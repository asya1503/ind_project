import tkinter as tk

def main():
    root = tk.Tk()
    root.title("Ввод текста")
    root.geometry("400x250")
    root.configure(bg="#f0f0f0")

    label = tk.Label(root, text="Введите текст:", font=("Arial", 12), bg="#f0f0f0")
    label.pack(pady=(20, 5))

    entry = tk.Entry(root, font=("Arial", 14), width=30)
    entry.pack(pady=5)
    entry.focus_set()


    def show_text():
        text = entry.get()
        result_label.config(text=f"Вы ввели: {text}")
        print(f"Введено: {text}")

    button = tk.Button(root, text="Показать", command=show_text, font=("Arial", 12))
    button.pack(pady=15)

    result_label = tk.Label(root, text="", font=("Arial", 12), bg="#f0f0f0", fg="#4A90E2")
    result_label.pack(pady=5)

    entry.bind("<Return>", lambda event: show_text())

    root.mainloop()


if __name__ == "__main__":
    main()