"""Данные образца стиля «Пульс контента»: вымышленная мастерская керамики, все цифры условные.
Берёт templates/puls-kontenta/bloki.html, пишет _puls-kontenta-stranica.html рядом. Дальше sobrat.py.

  py -3 primer/_puls-kontenta-zapolnit.py
"""
import json, os, random
from datetime import date, timedelta

TUT = os.path.dirname(os.path.abspath(__file__))
random.seed(14)
SEG = date(2026, 12, 20)
# тема, сила темы
TEMY = [
    ('5 ошибок, из-за которых кружка трескается в печи', 2.6), ('Первая миска за один вечер, без гончарного круга', 2.2),
    ('Глазурь, которая каждый раз выходит разной', 1.7), ('Сколько на самом деле стоит кружка ручной работы', 1.9),
    ('Что лепить с ребёнком в дождливые выходные', 1.4), ('Три глины для новичка: чем они отличаются', 1.1),
    ('Как я испортила 12 тарелок и чему научилась', 1.6), ('Ваза из одной ленты глины', 1.0),
    ('Почему ручка отваливается после обжига', 1.3), ('Обжиг дома: что можно, а что опасно', 1.5),
    ('Набор инструментов на кухне вместо магазина', 1.2), ('Подсвечник к празднику за 40 минут', 1.8),
    ('Как упаковать керамику, чтобы доехала целой', .8), ('Фактура листом, кружевом и вилкой', .9),
    ('Рабочий стол гончара: всё по местам', .6), ('Ответы на вопросы про уход за посудой', .5),
]
# призыв, слово, комментариев на 1000 просмотров
PRIZ = [
    ('Напиши КРУЖКА, и я пришлю список из 7 глазурей для первой кружки', 'КРУЖКА', 9.5),
    ('Хочешь схему миски? Оставь слово МИСКА под этим постом', 'МИСКА', 7.0),
    ('Какая из трёх нравится тебе: 1, 2 или 3?', '', 5.2),
    ('Слово ГЛИНА в комментарии, отвечу, какую взять под твою идею', 'ГЛИНА', 3.4),
    ('Сохрани, чтобы не потерять', '', .5),
    ('Подробности по ссылке в шапке профиля', '', .3),
]
# площадка: обычные просмотры, постов в неделю, форматы, есть ли комментарии
PL = {
    'instagram': (2300, 5, ['рилс', 'карусель', 'фото'], 1), 'vk': (900, 4, ['клип', 'карусель', 'фото'], .5),
    'telegram': (640, 3, ['пост'], .4), 'youtube': (1500, 3, ['шортс'], .35),
    'tiktok': (1900, 3, ['видео'], .6), 'pinterest': (420, 4, ['пин'], None),
}
posty = []
for pl, (baza, v_ned, formaty, kom) in PL.items():
    for i in range(182):
        d = SEG - timedelta(days=181 - i)
        if random.random() > v_ned / 7:
            continue
        t, sila = random.choice(TEMY)
        ch = random.choice([8, 9, 12, 13, 17, 18, 19, 19, 20, 21])
        rost = .75 + .5 * i / 181
        vr = (1.35 if ch >= 18 else 1.0) * (1.2 if d.weekday() in (2, 6) else 1.0)
        v = int(baza * sila * rost * vr * random.lognormvariate(-.25, .75))
        p = {'d': d.isoformat(), 'ch': ch, 'pl': pl, 'f': random.choice(formaty), 't': t, 'v': v,
             'l': int(v * random.uniform(.02, .06)), 's': int(v * random.uniform(.004, .02)), 'r': int(v * random.uniform(.002, .012))}
        if kom:
            tx, w, k = random.choices(PRIZ, [3, 2, 2, 2, 2, 2])[0]
            p.update(p=tx, c=int(v / 1000 * k * kom * random.uniform(.6, 1.4)))
            if w:
                p['w'] = w
        posty.append(p)
posty.sort(key=lambda p: (p['d'], p['ch']))

dni = []
for i in range(182):
    d = SEG - timedelta(days=181 - i)
    v = int((46 + i * .22) * random.uniform(.6, 1.5) * (1.3 if d.weekday() in (2, 6) else 1))
    k = int(v * random.uniform(.3, .45))
    dni.append({'d': d.isoformat(), 'v': v, 'k': k, 'z': int(k * random.uniform(.55, .8))})
viz = sum(x['v'] for x in dni[-30:])
ist = [['Instagram, ссылка в шапке', int(viz * .41)], ['Telegram-канал', int(viz * .22)], ['Поиск', int(viz * .15)], ['Pinterest', int(viz * .12)]]
ist.append(['Без метки', viz - sum(x[1] for x in ist)])


def tys(x): return f'{round(x):,}'.replace(',', ' ')


def razbor(konec):
    """выводы считаются из тех же постов, поэтому в образце слова не спорят с цифрами"""
    a, b = (konec - timedelta(days=6)).isoformat(), konec.isoformat()
    ned = [p for p in posty if a <= p['d'] <= b]
    luch = max(ned, key=lambda p: p['v'])
    s_pr = [p for p in ned if p.get('p')]
    kom = max(s_pr, key=lambda p: p['c'])
    pusto = max((p for p in s_pr if p['c'] < p['v'] / 1000), key=lambda p: p['v'])
    imya = {'instagram': 'Instagram', 'vk': 'ВКонтакте', 'telegram': 'Telegram', 'youtube': 'YouTube', 'tiktok': 'TikTok', 'pinterest': 'Pinterest'}
    mes = 'января февраля марта апреля мая июня июля августа сентября октября ноября декабря'.split()
    n0 = konec - timedelta(days=6)
    return {
        'nedelya': f'{n0.day} {mes[n0.month - 1]} - {konec.day} {mes[konec.month - 1]}',
        'srabotalo': [f'«{luch["t"]}» - {tys(luch["v"])} просмотров, {imya[luch["pl"]]}',
                      f'Больше всего комментариев дал призыв «{kom["p"]}»: {kom["c"]} под одним постом'],
        'proselo': [f'«{pusto["t"]}»: {tys(pusto["v"])} просмотров и {pusto["c"]} комментариев. Стоял призыв «{pusto["p"]}»'],
        'probuem': [f'Повторить тему «{luch["t"]}» с новым первым кадром', 'Поставить под неё призыв, который дал больше всего комментариев',
                    'Два поста выпустить в лучшее окно из раздела «Когда выходить»'],
    }


D = {'obrazec': True, 'sobrano': SEG.isoformat(), 'porog': 2000, 'posty': posty,
     'razbor': [razbor(SEG), razbor(SEG - timedelta(days=7))],
     'sayt': {'adres': 'glina.example', 'dni': dni, 'istochniki': ist, 'istochniki_dney': 30}}
h = open(os.path.join(TUT, '..', 'templates', 'puls-kontenta', 'bloki.html'), encoding='utf-8').read()
h = h.replace('[впиши: имя или название]', 'Мастерская «Глина»')
h = h.replace('[впиши: данные по формату из описания стиля, только настоящие цифры]', json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
open(os.path.join(TUT, '_puls-kontenta-stranica.html'), 'w', encoding='utf-8').write(h)
print('OK постов', len(posty), '· визитов за 30 дней', viz)
