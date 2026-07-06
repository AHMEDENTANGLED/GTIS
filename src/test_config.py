from core.config import config

print(config.get("project", "name"))

print(config.get("browser", "headless"))

print(config.get("product", "hsn"))