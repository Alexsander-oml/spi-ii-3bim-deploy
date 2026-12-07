import os

# O Render informa a porta pela variável PORT; localmente o padrão é 8000.
bind = f"0.0.0.0:{os.getenv('PORT', '8000')}"
workers = 1
threads = 4
