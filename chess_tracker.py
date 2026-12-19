import requests
# ПЕРЕД ИСПОЛЬЗОВАНИЕМ СТОРОННЕГО API ЖЕЛАТЕЛЬНО ВСЕГДА ЧИТАТЬ ДОКУМЕНТАЦИЮ!!! :)
def chess_get_stat(username, platform):
    '''Запрос JSON и его перевод в dict'''
    user_agent = 'MyChessStatProject/2.0 (contact:polshafake@mail.ru)' # Всегда указываем контактные данные
    headers = {'User-Agent': user_agent}

    # 1. Определяем название платформы и url
    if platform in ('chess.com', 'chess'): 
        url = f'https://api.chess.com/pub/player/{username}/stats'  # url Chess.com PubAPI 
          
    elif platform == 'lichess':
        url = f'https://lichess.org/api/user/{username}' # url LichessAPI
        
    else:
        print(f'Неизвестная платформа: {platform}')
        return None    
    # 2. Единый запрос для обеих платформ
    try:
        response = requests.get(url, headers=headers, timeout=10) # Запрашиваем данные у API. Иногда здесь нужно указывать параметры, но в нашем случае всё уже прописанно в url (username).
    except requests.RequestException as e:
        print(f'Ошибка сети: {e}.')
        return None
    # 3. Проверяем статус-код
    if response.status_code == 404:
        print(f'Ошибка: {response.status_code}, страница не найдена.')  
        return None 
    elif response.status_code == 429:
        print(f'Ошибка: {response.status_code}, превышено количество запросов. Попробуйте позднее.')
        return None
    elif 500 <= response.status_code < 600:
        print(f'Ошибка {response.status_code}, ошибка на стороне сервера.')
        return None
    elif not response.ok:
        print(f'Неожиданная ошибка: {response.status_code}')
        return None
    # 4. Разбираем JSON
    return response.json() # Переводим JSON-файл в удобный python формат (словарь)
    
def parse_chesscom_stat(reply) -> dict:
    '''Парсим статистику с chess.com в единый вид'''
    rapid = reply.get('chess_rapid', {})
    last = rapid.get('last', {})
    record = rapid.get('record', {})
    elo = last.get('rating', 'нет рейтинга')
    win = record.get('win', 0)
    loss = record.get('loss', 0)
    draw = record.get('draw', 0)
    all_games = win + loss + draw

    stat = {
        'Рейтинг в рапид': elo,
        'Побед': win,
        'Поражений': loss,
        'Ничьих': draw,
        'Количество игр': all_games
    }
    return stat
    
def parse_lichess_stat(reply) -> dict:
    '''Парсим статистику с Lichess в единый вид'''
    rapid = reply['perfs']['rapid']
    game_status = reply['count']
    elo = rapid['rating']
    win = game_status['win']
    loss = game_status['loss']
    draw = game_status['draw']
    all_games = game_status['all']

    stat = {
            'Рейтинг в рапид': elo,
            'Побед': win,
            'Поражений': loss,
            'Ничьих': draw,
            'Количество игр': all_games
        }
    return stat
    
    