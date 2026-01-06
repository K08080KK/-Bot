import sys
import os

# Додаємо корінь проекту в sys.path, щоб бачити папки handlers, states, models
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))