"""Намеренно плохой код (исходник для рефакторинга): комиссия маркетплейса по позициям заказа."""
def f(items, s=0):
    # плохо: магические числа, дублирование веток, нет обработки ошибок, кортеж вместо структуры
    out = []
    a = 0
    b = 0
    for i in items:
        if i["qty"] <= 0:
            continue
        t = i["price"] * i["qty"]
        if i["cat"] == "electronics":
            r = 0.07
            if t >= 100000:
                r = r - 0.02
            out.append(t * r)
        elif i["cat"] == "clothes":
            r = 0.12
            if t >= 100000:
                r = r - 0.02
            out.append(t * r)
        elif i["cat"] == "books":
            r = 0.10
            if t >= 100000:
                r = r - 0.02
            out.append(t * r)
        elif i["cat"] == "home":
            r = 0.09
            if t >= 100000:
                r = r - 0.02
            out.append(t * r)
        else:
            r = 0.15
            if t >= 100000:
                r = r - 0.02
            out.append(t * r)
        a = a + t * r
        b = b + t - t * r
    if s == 1:
        out.sort(reverse=True)
    return out, round(a, 2), round(b, 2)
