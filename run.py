# run.py
# Bu dosyayı çalıştırın

import subprocess
import sys
import os

def main():
    """Hesap makinesini başlatır"""
    print("🌸 MiniMath başlatılıyor...")
    
    # Ana dosyayı çalıştır
    try:
        subprocess.run([sys.executable, "main.py"])
    except Exception as e:
        print(f"Hata oluştu: {e}")
        input("Çıkmak için Enter'a basın...")

if __name__ == "__main__":
    main()