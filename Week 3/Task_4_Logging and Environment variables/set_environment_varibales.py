import os

os.environ["APP_NAME"] = "Library Management System"

app_name = os.getenv("APP_NAME")

print("Application:", app_name)