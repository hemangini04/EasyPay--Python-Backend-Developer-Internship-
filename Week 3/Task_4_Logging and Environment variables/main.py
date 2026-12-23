import os
from dotenv import load_dotenv

load_dotenv()

app_name = os.getenv("APP_NAME")
app_mode = os.getenv("APP_MODE")

print("Application Name:", app_name)
print("Application Mode:", app_mode)