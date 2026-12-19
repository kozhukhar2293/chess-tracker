from chess_tracker import chess_get_stat, parse_chesscom_stat, parse_lichess_stat


    
if __name__ == '__main__': # БеЗоПаСнОсТь
    # Запускаем программу
    while True: 
        '''Считывает ввод, выбирает парсер'''
        platform = input('Введите название платформы на которой зарегистрирован ваш аккаунт(Chess.com / Lichess)').lower().strip() # Запрашиваем название, приводим к нижнему регистру и удаляем пробелы
        if platform not in ('chess.com', 'lichess', 'chess'):
            print('Извините, мы не работаем с этими платформами, попробуйте ещё раз ввести название сервиса')
            continue
        username = input(f'Введите свой username на {platform} для получения статистики для аккаунта: ').strip() 
        reply = chess_get_stat(username, platform) # Обработанный ответ API
        if reply is None: # В случае неправильного ввода или других ошибок, reply пустой, как прописанно в chess_get_stat()
            continue # Просто переходим на следующую итерацию цикла
        if platform in ('chess.com', 'chess'): # Если пользователь указал платформу chess.com, вызываем функцию parse_chesscom_stat()
            stat = parse_chesscom_stat(reply) # Получаем статистику передавая reply в функцию
        elif platform == 'lichess': # То же самое но с Lichess
            stat = parse_lichess_stat(reply)
        for key, value in stat.items(): # Выводим статистику в формате ключ: значение, при помощи цикла
            print(f'{key}: {value}')    
        continue # Переходим на следующую итерацию
            