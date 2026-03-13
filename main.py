import tkinter as tk
from tkinter import messagebox, ttk
from calculator import Calculator
from history import HistoryManager
from constants import *

class ModernCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title(WINDOW_TITLE)
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_COLOR)
        

        self.calc = Calculator()
        self.history = HistoryManager()
        
        # Değişkenler
        self.current_input = ""
        self.last_result = 0
        self.current_operation = None
        self.first_number = None
        self.new_number = True
        self.setup_styles()
        self.setup_ui()
        self.bind_keyboard()
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TNotebook', background=BG_COLOR, borderwidth=0)
        style.configure('TNotebook.Tab', 
                       background=SECONDARY_BG,
                       foreground=TEXT_COLOR,
                       padding=[10, 5],
                       font=('Comic Sans MS', 10))
        style.map('TNotebook.Tab',
                 background=[('selected', BG_COLOR)],
                 foreground=[('selected', TEXT_COLOR)])
    
    def setup_ui(self):
        top_frame = tk.Frame(self.root, bg=BG_COLOR)
        top_frame.pack(fill='x', padx=10, pady=(10, 0))
        title_label = tk.Label(
            top_frame,
            text=f"🌸 {WINDOW_TITLE} 🌸",
            font=('Comic Sans MS', 16, 'bold'),
            bg=BG_COLOR,
            fg=TEXT_COLOR
        )
        title_label.pack()
        main_frame = tk.Frame(self.root, bg=BG_COLOR)
        main_frame.pack(expand=True, fill='both', padx=15, pady=10)
        display_frame = tk.Frame(main_frame, bg=BG_COLOR)
        display_frame.pack(fill='x', pady=(0, 15))
        display_inner = tk.Frame(display_frame, bg=DISPLAY_BG, highlightbackground=SECONDARY_BG, highlightthickness=2)
        display_inner.pack(fill='both', padx=2, pady=2)
        
        self.display = tk.Entry(
            display_inner,
            font=DISPLAY_FONT,
            bg=DISPLAY_BG,
            fg=TEXT_COLOR,
            justify='right',
            bd=0,
            state='readonly'
        )
        self.display.pack(fill='x', ipady=15)
        self.temp_display = tk.Label(
            display_frame,
            font=TEMP_DISPLAY_FONT,
            bg=BG_COLOR,
            fg=SECONDARY_TEXT,
            anchor='e'
        )
        self.temp_display.pack(fill='x', pady=(2, 0))
        notebook = ttk.Notebook(main_frame)
        notebook.pack(expand=True, fill='both')
        calc_frame = tk.Frame(notebook, bg=BG_COLOR)
        notebook.add(calc_frame, text='🧮 Hesap Makinesi')
        history_frame = tk.Frame(notebook, bg=BG_COLOR)
        notebook.add(history_frame, text='📜 Geçmiş')
        self.create_buttons(calc_frame)
        self.create_history_view(history_frame)
        bottom_frame = tk.Frame(self.root, bg=BG_COLOR)
        bottom_frame.pack(fill='x', pady=(0, 5))
        
        heart_label = tk.Label(
            bottom_frame,
            text="💕 with love 💕",
            font=('Comic Sans MS', 9),
            bg=BG_COLOR,
            fg=SECONDARY_TEXT
        )
        heart_label.pack()
        self.update_display("0")
        self.temp_display.config(text="✨ Hoş geldiniz! ✨")
    
    def create_buttons(self, parent):
        
        button_frame = tk.Frame(parent, bg=BG_COLOR)
        button_frame.pack(expand=True, fill='both')

        for i in range(8):
            button_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            button_frame.grid_columnconfigure(j, weight=1)
        
        color_map = {
            '💖': MEMORY_BTN_COLOR, 'MR': MEMORY_BTN_COLOR, 'M+': MEMORY_BTN_COLOR, 'M-': MEMORY_BTN_COLOR,
            'sin': FUNCTION_BTN_COLOR, 'cos': FUNCTION_BTN_COLOR, 'tan': FUNCTION_BTN_COLOR, 'log': FUNCTION_BTN_COLOR,
            '√': FUNCTION_BTN_COLOR, 'x²': FUNCTION_BTN_COLOR, 'x³': FUNCTION_BTN_COLOR, '!': FUNCTION_BTN_COLOR,
            'C': CLEAR_BTN_COLOR, '⌫': CLEAR_BTN_COLOR, '%': OPERATOR_BTN_COLOR, '÷': OPERATOR_BTN_COLOR,
            '7': NUMBER_BTN_COLOR, '8': NUMBER_BTN_COLOR, '9': NUMBER_BTN_COLOR, '×': OPERATOR_BTN_COLOR,
            '4': NUMBER_BTN_COLOR, '5': NUMBER_BTN_COLOR, '6': NUMBER_BTN_COLOR, '-': OPERATOR_BTN_COLOR,
            '1': NUMBER_BTN_COLOR, '2': NUMBER_BTN_COLOR, '3': NUMBER_BTN_COLOR, '+': OPERATOR_BTN_COLOR,
            '±': NUMBER_BTN_COLOR, '0': NUMBER_BTN_COLOR, '.': NUMBER_BTN_COLOR, '=': EQUAL_BTN_COLOR
        }
        
        hover_map = {
            '💖': MEMORY_HOVER, 'MR': MEMORY_HOVER, 'M+': MEMORY_HOVER, 'M-': MEMORY_HOVER,
            'sin': FUNCTION_HOVER, 'cos': FUNCTION_HOVER, 'tan': FUNCTION_HOVER, 'log': FUNCTION_HOVER,
            '√': FUNCTION_HOVER, 'x²': FUNCTION_HOVER, 'x³': FUNCTION_HOVER, '!': FUNCTION_HOVER,
            'C': CLEAR_HOVER, '⌫': CLEAR_HOVER, '%': OPERATOR_HOVER, '÷': OPERATOR_HOVER,
            '7': NUMBER_HOVER, '8': NUMBER_HOVER, '9': NUMBER_HOVER, '×': OPERATOR_HOVER,
            '4': NUMBER_HOVER, '5': NUMBER_HOVER, '6': NUMBER_HOVER, '-': OPERATOR_HOVER,
            '1': NUMBER_HOVER, '2': NUMBER_HOVER, '3': NUMBER_HOVER, '+': OPERATOR_HOVER,
            '±': NUMBER_HOVER, '0': NUMBER_HOVER, '.': NUMBER_HOVER, '=': EQUAL_HOVER
        }
        for i, row in enumerate(BUTTONS):
            for j, text in enumerate(row):
                bg_color = color_map.get(text, NUMBER_BTN_COLOR)
                hover_color = hover_map.get(text, NUMBER_HOVER)
                
                btn_frame = tk.Frame(button_frame, bg=bg_color, highlightbackground=SECONDARY_BG, highlightthickness=1)
                btn_frame.grid(row=i, column=j, padx=2, pady=2, sticky='nsew')
                
                btn = tk.Button(
                    btn_frame,
                    text=text,
                    bg=bg_color,
                    fg=TEXT_COLOR,
                    font=BUTTON_FONT,
                    bd=0,
                    padx=5,
                    pady=5,
                    cursor="heart",
                    command=lambda x=text: self.button_click(x)
                )
                btn.pack(fill='both', expand=True, padx=1, pady=1)

                btn.bind("<Enter>", lambda e, b=btn, c=hover_color: b.config(bg=c))
                btn.bind("<Leave>", lambda e, b=btn, c=bg_color: b.config(bg=c))
    
    def create_history_view(self, parent):
        frame = tk.Frame(parent, bg=BG_COLOR)
        frame.pack(expand=True, fill='both', padx=10, pady=10)
        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side='right', fill='y')
        
        self.history_listbox = tk.Listbox(
            frame,
            yscrollcommand=scrollbar.set,
            bg=DISPLAY_BG,
            fg=TEXT_COLOR,
            font=('Comic Sans MS', 10),
            selectmode='single',
            height=12,
            bd=1,
            relief='solid'
        )
        self.history_listbox.pack(expand=True, fill='both')
        
        scrollbar.config(command=self.history_listbox.yview)
        btn_frame = tk.Frame(parent, bg=BG_COLOR)
        btn_frame.pack(fill='x', pady=10)
        clear_btn = tk.Button(
            btn_frame,
            text="🗑️ Geçmişi Temizle",
            bg=CLEAR_BTN_COLOR,
            fg=TEXT_COLOR,
            font=('Comic Sans MS', 10),
            bd=0,
            padx=15,
            pady=8,
            cursor="heart",
            command=self.clear_history
        )
        clear_btn.pack(side='left', padx=5, expand=True, fill='x')
        delete_btn = tk.Button(
            btn_frame,
            text="❌ Sonuncuyu Sil",
            bg=FUNCTION_BTN_COLOR,
            fg=TEXT_COLOR,
            font=('Comic Sans MS', 10),
            bd=0,
            padx=15,
            pady=8,
            cursor="heart",
            command=self.delete_last_history
        )
        delete_btn.pack(side='left', padx=5, expand=True, fill='x')
        refresh_btn = tk.Button(
            btn_frame,
            text="🔄 Yenile",
            bg=MEMORY_BTN_COLOR,
            fg=TEXT_COLOR,
            font=('Comic Sans MS', 10),
            bd=0,
            padx=15,
            pady=8,
            cursor="heart",
            command=self.refresh_history
        )
        refresh_btn.pack(side='left', padx=5, expand=True, fill='x')

        for btn in [clear_btn, delete_btn, refresh_btn]:
            original_color = btn.cget('bg')
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=SECONDARY_BG))
            btn.bind("<Leave>", lambda e, b=btn, c=original_color: b.config(bg=c))
        self.refresh_history()
    
    def button_click(self, value):
        
        try:

            if value == '💖':
                messagebox.showinfo("💕", "Senin için özel bir hesap makinesi! 💕")
                return

            if value == '÷':
                value = '/'
            elif value == '×':
                value = '*'

            if value.isdigit() or value == '.':
                self.number_click(value)
        
            elif value in ['+', '-', '*', '/']:
                self.operator_click(value)
            
            elif value == '=':
                self.equal_click()
            

            elif value == 'C':
                self.clear_click()
            

            elif value == '⌫':
                self.backspace_click()
            

            elif value == '±':
                self.sign_change()
            

            elif value == '%':
                self.percentage_click()
            

            elif value == '√':
                self.square_root_click()
            elif value == 'x²':
                self.square_click()
            elif value == 'x³':
                self.cube_click()
            elif value == '!':
                self.factorial_click()
            elif value in ['sin', 'cos', 'tan']:
                self.trigonometry_click(value)
            elif value == 'log':
                self.log_click()
            
            elif value == 'MR':
                self.memory_recall_click()
            elif value == 'M+':
                self.memory_add_click()
            elif value == 'M-':
                self.memory_subtract_click()
        
        except Exception as e:
            messagebox.showerror("Hata 💔", str(e))
            self.clear_click()
    
    def number_click(self, num):

        if self.new_number:
            self.current_input = num
            self.new_number = False
        else:
            if num == '.' and '.' in self.current_input:
                return
            self.current_input += num
        
        self.update_display(self.current_input)
    
    def operator_click(self, op):

        if self.current_input:
            self.first_number = float(self.current_input)
            self.current_operation = op
            self.new_number = True
            op_symbol = {'+': '➕', '-': '➖', '*': '✖️', '/': '➗'}.get(op, op)
            self.temp_display.config(text=f"{self.first_number} {op_symbol}")
    
    def equal_click(self):

        if self.current_operation and self.first_number is not None and self.current_input:
            second_number = float(self.current_input)
            
            if self.current_operation == '+':
                result = self.calc.add(self.first_number, second_number)
            elif self.current_operation == '-':
                result = self.calc.subtract(self.first_number, second_number)
            elif self.current_operation == '*':
                result = self.calc.multiply(self.first_number, second_number)
            elif self.current_operation == '/':
                result = self.calc.divide(self.first_number, second_number)
            

            if result.is_integer():
                result_display = str(int(result))
            else:
                result_display = f"{result:.6f}".rstrip('0').rstrip('.')
            
            self.update_display(result_display)
            
            op_symbol = {'+': '➕', '-': '➖', '*': '✖️', '/': '➗'}.get(self.current_operation, self.current_operation)
            self.temp_display.config(text=f"{self.first_number} {op_symbol} {second_number} =")
            

            self.history.add_operation(
                f"{self.first_number} {self.current_operation} {second_number}",
                result_display
            )
            
            self.current_input = result_display
            self.first_number = result
            self.new_number = True
            self.refresh_history()
    
    def clear_click(self):

        self.current_input = ""
        self.first_number = None
        self.current_operation = None
        self.new_number = True
        self.update_display("0")
        self.temp_display.config(text="✨ Temizlendi ✨")
    
    def backspace_click(self):

        if self.current_input and len(self.current_input) > 1 and self.current_input != "0":
            self.current_input = self.current_input[:-1]
        else:
            self.current_input = "0"
            self.new_number = True
        self.update_display(self.current_input)
    
    def sign_change(self):

        if self.current_input and self.current_input != "0":
            if self.current_input.startswith('-'):
                self.current_input = self.current_input[1:]
            else:
                self.current_input = '-' + self.current_input
            self.update_display(self.current_input)
    
    def percentage_click(self):

        if self.current_input:
            value = float(self.current_input)
            result = value / 100
            self.current_input = str(result)
            self.update_display(self.current_input)
    
    def square_root_click(self):

        if self.current_input:
            value = float(self.current_input)
            result = self.calc.square_root(value)
            self.update_display(str(result))
            self.history.add_operation(f"√{value}", result)
            self.new_number = True
    
    def square_click(self):

        if self.current_input:
            value = float(self.current_input)
            result = value ** 2
            self.update_display(str(result))
            self.history.add_operation(f"{value}²", result)
            self.new_number = True
    
    def cube_click(self):

        if self.current_input:
            value = float(self.current_input)
            result = value ** 3
            self.update_display(str(result))
            self.history.add_operation(f"{value}³", result)
            self.new_number = True
    
    def factorial_click(self):

        if self.current_input:
            value = float(self.current_input)
            result = self.calc.factorial(value)
            self.update_display(str(result))
            self.history.add_operation(f"{value}!", result)
            self.new_number = True
    
    def trigonometry_click(self, func):

        if self.current_input:
            value = float(self.current_input)
            if func == 'sin':
                result = self.calc.sin(value)
            elif func == 'cos':
                result = self.calc.cos(value)
            elif func == 'tan':
                result = self.calc.tan(value)
            

            if abs(result) < 1e-10:
                result = 0
            
            result_display = f"{result:.6f}".rstrip('0').rstrip('.')
            if '.' in result_display and len(result_display.split('.')[1]) > 4:
                result_display = f"{result:.4f}"
            
            self.update_display(result_display)
            self.history.add_operation(f"{func}({value}°)", f"{result:.4f}")
            self.new_number = True
    
    def log_click(self):

        if self.current_input:
            value = float(self.current_input)
            result = self.calc.log(value)
            result_display = f"{result:.6f}".rstrip('0').rstrip('.')
            self.update_display(result_display)
            self.history.add_operation(f"log({value})", result_display)
            self.new_number = True
    
    def memory_recall_click(self):

        memory = self.calc.memory_recall()
        self.current_input = str(memory)
        self.update_display(self.current_input)
        self.new_number = True
        self.temp_display.config(text=f"📝 Hafızadan: {memory}")
    
    def memory_add_click(self):

        if self.current_input:
            value = float(self.current_input)
            current_memory = self.calc.memory_recall()
            self.calc.memory_store(current_memory + value)
            self.temp_display.config(text=f"💾 Hafızaya eklendi: {value}")
    
    def memory_subtract_click(self):

        if self.current_input:
            value = float(self.current_input)
            current_memory = self.calc.memory_recall()
            self.calc.memory_store(current_memory - value)
            self.temp_display.config(text=f"💾 Hafızadan çıkarıldı: {value}")
    
    def update_display(self, value):

        self.display.config(state='normal')
        self.display.delete(0, tk.END)
        self.display.insert(0, value)
        self.display.config(state='readonly')
    
    def refresh_history(self):

        self.history_listbox.delete(0, tk.END)
        for entry in self.history.get_history():
            self.history_listbox.insert(tk.END, 
                f"🌸 {entry['timestamp']} - {entry['operation']} = {entry['result']}")
    
    def clear_history(self):

        if messagebox.askyesno("Onay 💭", "Geçmişi temizlemek istediğinizden emin misiniz?"):
            self.history.clear_history()
            self.refresh_history()
            messagebox.showinfo("💕", "Geçmiş temizlendi!")
    
    def delete_last_history(self):
        self.history.delete_last()
        self.refresh_history()
    
    def bind_keyboard(self):
        self.root.bind('<Key>', self.key_press)
    
    def key_press(self, event):
        key = event.char
        
        if key.isdigit() or key == '.':
            self.button_click(key)
        elif key in ['+', '-', '*', '/']:
            self.button_click(key)
        elif key == '\r':  # Enter
            self.button_click('=')
        elif key == '\x08':  # Backspace
            self.button_click('⌫')
        elif key == '\x1b':  # Escape
            self.button_click('C')

if __name__ == "__main__":
    root = tk.Tk()
    app = ModernCalculator(root)
    root.mainloop()