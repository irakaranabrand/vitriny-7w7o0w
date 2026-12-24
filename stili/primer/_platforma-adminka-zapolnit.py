"""Собирает образец стиля «Админка платформы»: берёт templates/platforma-adminka/bloki.html, ставит данные условного клуба
(тот же клуб «Мастерская», что в образце стиля 8: комплект 7 + 8 + 9) и пишет primer/_platforma-adminka-stranica.html.
Дальше: sobrat.py primer/_platforma-adminka-stranica.html primer/palitra-elektrik.json primer/platforma-adminka-primer.html --stil platforma-adminka
Клуб, люди, почты (домен example.com), телефоны, суммы и даты условные"""
import pathlib, re, sys

SK = pathlib.Path(__file__).resolve().parent.parent
D = {
    'название платформы': 'Мастерская', 'буква платформы': 'М', 'адрес сайта без https': 'masterskaya-primer.ru',
    'адрес страницы пульса': 'puls-kontenta-primer.html',
    'сегодняшняя дата словами': 'Пятница, 11 декабря', 'имя и фамилия владелицы': 'Вера Орлова',
    'продукт 1': 'Клуб «Мастерская»', 'тип продукта 1': 'Клуб по подписке', 'цена продукта 1 числом': '1490', 'адрес продукта 1': 'klub',
    'продукт 2': 'Тренинг «Небо и облака»', 'тип продукта 2': 'Поток', 'цена продукта 2 числом': '4900', 'адрес продукта 2': 'nebo',
    'продукт 3': 'Мини-курс «Цветы за вечер»', 'тип продукта 3': 'Мини-курс', 'цена продукта 3 числом': '490', 'адрес продукта 3': 'cvety',
    'продукт 4': 'Интенсив «Портрет»', 'тип продукта 4': 'Интенсив', 'цена продукта 4 числом': '2900', 'адрес продукта 4': 'portret',
}

src = (SK / 'templates' / 'platforma-adminka' / 'bloki.html').read_text(encoding='utf-8')
def rep(m):
    k = m.group(1).strip()
    if k not in D:
        sys.exit(f'СТОП: нет значения для «{k}»')
    return D[k]
out = re.sub(r'\[впиши:\s*([^\]]+)\]', rep, src)
out = out.replace('<title>Мастерская · админка</title>', '<title>Мастерская, образец · админка платформы</title>')
(SK / 'primer' / '_platforma-adminka-stranica.html').write_text(out, encoding='utf-8')
print('OK primer/_platforma-adminka-stranica.html')
