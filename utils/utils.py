# 1е импорты это то, что поставляется с python
import json
from datetime import datetime

# 2е импорты это то, что установлено дополнительно
import requests


def get_operations_url(url):
    """
    Функция которая отвечает за получение данных по переданному url-адресу
    :param url:
        str - строка с адресом ресурса
    :return:
        tuple - (полученные данные либо NONE, Статус код запроса)
    """
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json(), "INFO: Данные получены успешно!\n"
        return None, f'INFO: ошибка status_code: {response.status_code}\n'
    except requests.exceptions.ConnectionError:
        return None, f'INFO: ошибка status_code: requests.exceptions.ConnectionError'
    except requests.exceptions.JSONDecodeError:
        return None, f'INFO: ошибка status_code: requests.exceptions.JSONDecodeError'


if __name__ == '__main__':
    OPERATIONS_URL = "https://www.jsonkeeper.com/b/VK9M"
    print(get_operations_url(OPERATIONS_URL))
