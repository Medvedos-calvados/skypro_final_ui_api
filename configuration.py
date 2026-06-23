import os

# Переключаем UI на HTTP без SSL для стабильности на локальной машине
BASE_URL_UI: str = "http://herokuapp.com"
BASE_URL_API: str = "https://reqres.in"

# Тестовые данные
TEST_USER_EMAIL: str = os.getenv("CHITAI_USER_EMAIL", "eve.holt@reqres.in")
TEST_USER_PASSWORD: str = os.getenv("CHITAI_USER_PASSWORD", "cityslick")
AUTH_TOKEN: str = os.getenv("CHITAI_AUTH_TOKEN", "QpwL5tke4Pnpja7X4")
