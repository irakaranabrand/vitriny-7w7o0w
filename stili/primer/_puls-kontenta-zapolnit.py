"""Данные образца стиля «Пульс контента»: та же вымышленная «Мастерская» (акварель), что в образцах стилей 8 и 9.
Все посты и цифры условные. Пишет _puls-kontenta-stranica.html, данные вшивает внутрь, чтобы образец был одним файлом.
Дальше: sobrat.py primer/_puls-kontenta-stranica.html primer/palitra-elektrik.json primer/puls-kontenta-primer.html --stil puls-kontenta
"""
import base64, json, os, random
from datetime import datetime, timedelta

TUT = os.path.dirname(os.path.abspath(__file__))
random.seed(9)
SEG = datetime(2026, 12, 20, 21, 30)
DNEY = 365
# тема, сила темы, ниша, цвета картинки
TEMY = [
    ('5 ошибок, из-за которых акварель превращается в грязь', 2.6, 'kisti', '#7FB2FF #F2A7C3'), ('Небо за 15 минут: три краски и одна кисть', 2.2, 'kisti', '#4F8FEF #FFD9A8'),
    ('Почему бумага идёт волнами и как это исправить', 1.7, 'kisti', '#B9D3F5 #8FA6C9'), ('Первый портрет без ластика', 1.5, 'kisti', '#F3C6B4 #A8615A'),
    ('Как смешать живой зелёный, а не болотный', 1.4, 'kisti', '#8CC9A1 #F5E08A'), ('Пионы одним движением кисти', 1.9, 'kisti', '#F48FB1 #8BC4A0'),
    ('Скетчбук на неделю: семь маленьких сюжетов', 1.1, 'kisti', '#FFE3B8 #6C8FD6'), ('Что нарисовать, когда нет вдохновения', 1.3, 'kisti', '#C9B6F2 #FFC7A1'),
    ('Сколько стоит начать рисовать: мой чек', 1.8, 'dohod', '#D7E6FF #35507F'), ('Как я продала первую открытку ручной работы', 1.6, 'dohod', '#FFD1DC #5B7FBF'),
    ('Мастер-класс дома: как собрать первую группу', 1.0, 'dohod', '#F6D9A9 #48689E'), ('Цена картины: считаю на своём примере', 1.2, 'dohod', '#BFE0E8 #E08E79'),
]
# ниша, слово, текст, куда, комментариев на 1000 просмотров
PRIZ = [
    ('kisti', 'НЕБО', 'Напиши НЕБО в комментариях, и я пришлю урок с тремя красками для первого заката', 'k', 9.5),
    ('kisti', 'ПИОН', 'Хочешь схему мазков? Оставь слово ПИОН под постом, отправлю в личку', 'k', 7.0),
    ('kisti', 'БУМАГА', 'Слово БУМАГА в комменты, отвечу, какую взять под твою технику', 'k', 3.4),
    ('kisti', 'УРОК', 'Урок по слову УРОК, ссылка в шапке профиля', 's', .3),
    ('dohod', 'ЦЕНА', 'Напиши ЦЕНА, пришлю таблицу, где видно, сколько брать за работу', 'k', 6.2),
    ('dohod', 'ГРУППА', 'Пиши слово ГРУППА в комментах, отправлю план первого мастер-класса', 'k', 2.6),
    ('dohod', 'ОТКРЫТКА', 'Если интересно, комментируй словом ОТКРЫТКА', 'k', .5),
]
# аккаунт: площадка, обычные просмотры, постов в неделю, форматы, доля комментариев, отдаёт ли сохранения
AKK = {
    'instagram': ('instagram', 2300, 5, ['rils', 'karusel', 'foto'], 1, 1), 'vk': ('vk', 900, 4, ['video', 'karusel', 'foto'], .5, 0),
    'tiktok': ('tiktok', 1900, 3, ['rils'], .6, 1), 'youtube': ('youtube', 1500, 3, ['video'], 0, 0),
    'pinterest': ('pinterest', 420, 4, ['pin'], 0, 1), 'telegram': ('telegram', 640, 3, ['tg'], 0, 0),
}


def kartinka(i, cveta):
    """маленькая нарисованная миниатюра: пятна акварели, без чужих фото"""
    a, b = cveta.split()
    r = random.Random(i)
    pyat = ''.join(f'<circle cx="{r.randint(5, 49)}" cy="{r.randint(8, 60)}" r="{r.randint(9, 20)}" fill="{r.choice([a, b, "#fff"])}" opacity=".{r.randint(35, 75)}"/>' for _ in range(6))
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 68"><rect width="54" height="68" fill="{a}"/><rect y="42" width="54" height="26" fill="{b}" opacity=".7"/>{pyat}</svg>'
    return 'data:image/svg+xml;base64,' + base64.b64encode(s.encode()).decode()


posty = []
for key, (pl, baza, v_ned, formaty, kom, sohr) in AKK.items():
    for i in range(DNEY):
        d = SEG - timedelta(days=DNEY - 1 - i)
        if random.random() > v_ned / 7:
            continue
        n = random.choices(range(len(TEMY)), [t[1] for t in TEMY])[0]
        tema, sila, nisha, _ = TEMY[n]
        d = d.replace(hour=random.choice([8, 9, 12, 13, 17, 18, 19, 19, 20]), minute=random.choice([0, 15, 30]))
        v = int(baza * sila * (.7 + .5 * i / DNEY) * (1.35 if d.hour >= 18 else 1) * (1.2 if d.weekday() in (2, 6) else 1) * random.lognormvariate(-.25, .75))
        p = {'id': f'{key}-{i}', 'akk': key, 'pl': pl, 'fm': random.choice(formaty), 'dt': d.isoformat(timespec='seconds'), 'tx': tema, 'n': nisha, 'img': f'k{n}', 'v': v,
             'l': int(v * random.uniform(.02, .06)), 'est_cifry': True, 'priz': []}
        if pl == 'youtube':
            p['tolko_v'] = True
        else:
            p['sh'] = int(v * random.uniform(.002, .012))
        if sohr:
            p['s'] = int(v * random.uniform(.004, .02))
        if kom:
            var = [j for j, z in enumerate(PRIZ) if z[0] == nisha]
            j = random.choice(var)
            p.update(pi=j, priz=[PRIZ[j][1]], c=int(v / 1000 * PRIZ[j][4] * kom * random.uniform(.6, 1.4)))
        posty.append(p)
posty.sort(key=lambda p: p['dt'], reverse=True)

dni, kod = [], []
for i in range(DNEY):
    d = SEG - timedelta(days=DNEY - 1 - i)
    s = int((46 + i * .15) * random.uniform(.6, 1.5) * (1.3 if d.weekday() in (2, 6) else 1))
    dni.append({'d': d.date().isoformat(), 'seansy': s, 'polz': int(s * random.uniform(.7, .85))})
    for otk, dolya in (('Instagram', .2), ('TikTok', .07), ('ВКонтакте', .05), ('Без метки', .04)):
        x = int(s * dolya * random.uniform(.6, 1.5))
        if x:
            u, r = int(x * random.uniform(.5, .85)), random.random()
            kod.append({'d': d.date().isoformat(), 'set': otk, 'prishli': x, 'ushli': u, 'urok': int(u * .6 * r + u * .3), 'tablica': u - int(u * .6 * r + u * .3)})


def za(p): return sum(x['seansy'] for x in dni[-p:])
PER = (7, 14, 30, 90, 180)
IST = [('Instagram', .34), ('Прямые заходы и ссылка в шапке', .22), ('Поиск Яндекса', .15), ('Pinterest', .12), ('Поиск Google', .09), ('ВКонтакте', .08)]
STR = [('главная', .38, '/'), ('/slovo', .3, '/slovo'), ('/klub', .14, '/klub'), ('/nebo', .1, '/nebo'), ('/otzyvy', .05, '/otzyvy')]


def tys(x): return f'{round(x):,}'.replace(',', ' ')


def razbor(konec):
    """выводы считаются из тех же постов, поэтому в образце слова не спорят с цифрами"""
    a, b = (konec - timedelta(days=6)).date().isoformat(), konec.date().isoformat()
    ned = [p for p in posty if a <= p['dt'][:10] <= b]
    luch = max(ned, key=lambda p: p['v'])
    s_pr = [p for p in ned if 'pi' in p]
    kom = max(s_pr, key=lambda p: p['c'])
    pusto = max((p for p in s_pr if p['c'] < p['v'] / 1000), key=lambda p: p['v'])
    imya = {'instagram': 'Instagram', 'vk': 'ВКонтакте', 'telegram': 'Telegram', 'youtube': 'YouTube', 'tiktok': 'TikTok', 'pinterest': 'Pinterest'}
    mes = 'января февраля марта апреля мая июня июля августа сентября октября ноября декабря'.split()
    n0 = konec - timedelta(days=6)
    return {'nedelya': f'{n0.day} {mes[n0.month - 1]} - {konec.day} {mes[konec.month - 1]}',
            'punkty': [{'z': '↑', 't': f'Залетело: «{luch["tx"]}»', 'o': f'{tys(luch["v"])} просмотров, {imya[luch["pl"]]}. Тема сильная, её можно повторить с новым первым кадром'},
                       {'z': '💬', 't': f'Лучший призыв: слово {kom["priz"][0]}', 'o': f'{kom["c"]} комментариев под одним постом. Подарок назван конкретно, поэтому за ним пишут'},
                       {'z': '↓', 't': f'Смотрят, но не пишут: «{pusto["tx"]}»', 'o': f'{tys(pusto["v"])} просмотров и {pusto["c"]} комм. Тему оставить, призыв заменить'}],
            'dalshe': f'повторить тему-лидера во вторник вечером и поставить под неё призыв со словом {kom["priz"][0]}'}


D = {'sobrano': SEG.isoformat(timespec='seconds'), 'ne_obnovilos': [],
     'nastr': {'imya': 'Мастерская', 'podpis': 'Мастерская, образец', 'nazad': {'url': 'platforma-adminka-primer.html#panel', 'tekst': 'На главную'}},
     'nishi': [{'key': 'kisti', 'imya': 'Уроки', 'porog': 3000}, {'key': 'dohod', 'imya': 'Доход', 'porog': 2000}],
     'akkaunty': [{'key': k, 'pl': x[0], 'podpis': None} for k, x in AKK.items()], 'posty': posty,
     'prizyvy': [{'w': w, 't': t, 'kuda': k} for _, w, t, k, _ in PRIZ], 'kart': {f'k{i}': kartinka(i, t[3]) for i, t in enumerate(TEMY)},
     'kod': {'adres': '/slovo', 's': dni[0]['d'], 'voronki': {'urok': 'Урок', 'tablica': 'Таблица цен'}, 'dni': kod},
     'sayt': {'domen': 'masterskaya-primer.ru', 'dni': dni, 'mobilnyh': 83,
              'istochniki_po_periodam': {p: [{'imya': n, 'seansy': int(za(p) * d)} for n, d in IST] for p in PER},
              'stranicy_po_periodam': {p: [{'imya': n, 'put': u, 'seansy': int(za(p) * d)} for n, d, u in STR] for p in PER}}}


def js(x): return json.dumps(x, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


h = open(os.path.join(TUT, '..', 'templates', 'puls-kontenta', 'bloki.html'), encoding='utf-8').read()
h = h.replace('[впиши: имя или название]', 'Мастерская, образец')
h = h.replace('<script src="dannye.js"></script>\n<script src="vyvody.js"></script>', f'<script>window.DANNYE={js(D)};window.VYVODY={js([razbor(SEG), razbor(SEG - timedelta(days=7))])};</script>')
h = h.replace('<p class="note" id="foot"></p>', '<p class="note"><b>Это образец.</b> Мастерская, посты и все цифры придуманы</p>\n    <p class="note" id="foot"></p>')
open(os.path.join(TUT, '_puls-kontenta-stranica.html'), 'w', encoding='utf-8').write(h)
print('OK постов', len(posty), '· визитов за 30 дней', za(30), '·', len(h) // 1024, 'КБ')
