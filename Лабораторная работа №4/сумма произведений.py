import json

def task():
    with open('input.json', 'r') as f:
        data = json.load(f)

    total = 0  #сумма

    for item in data: #берем каждый элемент по очереди
        score = item["score"]
        weight = item["weight"]

        total += score * weight

    return round(total, 3)  #округление


print(task())