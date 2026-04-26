try:
    print("Importing flask...")
    import flask
    print("Flask imported.")
except Exception as e:
    print(f"Flask failed: {e}")

try:
    print("Importing flask_cors...")
    import flask_cors
    print("Flask_cors imported.")
except Exception as e:
    print(f"Flask_cors failed: {e}")

try:
    print("Importing google.genai...")
    from google import genai
    print("Google GenAI imported.")
except Exception as e:
    print(f"Google GenAI failed: {e}")

try:
    print("Importing app modules...")
    import time
    from datetime import datetime, timedelta
    import hashlib
    import json
    import os
    print("Standard modules imported.")
except Exception as e:
    print(f"Standard modules failed: {e}")
