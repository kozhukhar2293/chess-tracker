from chess_tracker import parse_chesscom_stat, parse_lichess_stat

def test_parse_chesscom_stat():
    # Создаю входные данные, как-будто это ответ chess.com
    reply = {
        'chess_rapid': {
            'last': {'rating': 911},
            'record': {'win': 111, 'loss': 58, 'draw': 12}
        }
    }
    # Вызываем функции parse_chesscom_stat
    result = parse_chesscom_stat(reply)
    # Сравниваем ответ функции и наши данные из reply 
    assert result['Рейтинг в рапид'] == 911
    assert result['Побед'] == 111
    assert result['Поражений'] == 58
    assert result['Ничьих'] == 12
    assert result['Количество игр'] == 181

def test_parse_lichess_stat():
    # Делаю то же самое что и выше, но немного изменяю reply, под LichessAPI 
    reply = {
        'perfs': {
            'rapid': {
                'rating': 1210
            }
            
        },
        'count': {
            'win': 133,
            'loss': 60,
            'draw': 12,
            'all': 205
                    }
    } 

    result = parse_lichess_stat(reply)

    assert result['Рейтинг в рапид'] == 1210
    assert result['Побед'] == 133
    assert result['Поражений'] == 60
    assert result['Ничьих'] == 12
    assert result['Количество игр'] == 205

def test_parse_chesscom_stat_zero():
    # Отдельный тест если результат пустой список
    result = parse_chesscom_stat({})
    assert result['Рейтинг в рапид'] == 'нет рейтинга'
    assert result['Побед'] == 0
    assert result['Поражений'] == 0
    assert result['Ничьих'] == 0
    assert result['Количество игр'] == 0