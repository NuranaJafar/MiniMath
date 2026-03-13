# history.py
import json
from datetime import datetime
import os

class HistoryManager:
    def __init__(self, filename="calculator_history.json"):
        self.filename = filename
        self.history = []
        self.load_history()
    
    def load_history(self):

        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    self.history = json.load(f)
            except:
                self.history = []
    
    def save_history(self):

        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)
    
    def add_operation(self, operation, result):

        entry = {
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'operation': operation,
            'result': str(result)
        }
        self.history.append(entry)
        self.save_history()
    
    def get_history(self):

        return self.history
    
    def clear_history(self):

        self.history = []
        self.save_history()
    
    def delete_last(self):

        if self.history:
            self.history.pop()
            self.save_history()