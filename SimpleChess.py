deck = {'8a': 'Rb', '8b': 'Nb', '8c': 'Bb', '8d': 'Qb', '8e': 'Kb', '8f': 'Bb', '8g': 'Nb', '8h': 'Rb',
        '7a': 'Pb', '7b': 'Pb', '7c': 'Pb', '7d': 'Pb', '7e': 'Pb', '7f': 'Pb', '7g': 'Pb', '7h': 'Pb',
        '6a': '  ', '6b': '  ', '6c': '  ', '6d': '  ', '6e': '  ', '6f': '  ', '6g': '  ', '6h': '  ',
        '5a': '  ', '5b': '  ', '5c': '  ', '5d': '  ', '5e': '  ', '5f': '  ', '5g': '  ', '5h': '  ',
        '4a': '  ', '4b': '  ', '4c': '  ', '4d': '  ', '4e': '  ', '4f': '  ', '4g': '  ', '4h': '  ',
        '3a': '  ', '3b': '  ', '3c': '  ', '3d': '  ', '3e': '  ', '3f': '  ', '3g': '  ', '3h': '  ',
        '2a': 'Pw', '2b': 'Pw', '2c': 'Pw', '2d': 'Pw', '2e': 'Pw', '2f': 'Pw', '2g': 'Pw', '2h': 'Pw',
        '1a': 'Rw', '1b': 'Nw', '1c': 'Bw', '1d': 'Qw', '1e': 'Kw', '1f': 'Bw', '1g': 'Nw', '1h': 'Rw'}

def printBoard(board):
    print('   A  B  C  D  E  F  G  H')
    print('8 ' + board['8a'] + '|' + board['8b'] + '|' + board['8c'] + '|' + board['8d'] + '|' + board['8e'] + '|' + board['8f'] + '|' + board['8g'] + '|' + board['8h'])
    print('  --+--+--+--+--+--+--+--')
    print('7 ' + board['7a'] + '|' + board['7b'] + '|' + board['7c'] + '|' + board['7d'] + '|' + board['7e'] + '|' + board['7f'] + '|' + board['7g'] + '|' + board['7h'])
    print('  --+--+--+--+--+--+--+--')
    print('6 ' + board['6a'] + '|' + board['6b'] + '|' + board['6c'] + '|' + board['6d'] + '|' + board['6e'] + '|' + board['6f'] + '|' + board['6g'] + '|' + board['6h'])
    print('  --+--+--+--+--+--+--+--')
    print('5 ' + board['5a'] + '|' + board['5b'] + '|' + board['5c'] + '|' + board['5d'] + '|' + board['5e'] + '|' + board['5f'] + '|' + board['5g'] + '|' + board['5h'])
    print('  --+--+--+--+--+--+--+--')
    print('4 ' + board['6a'] + '|' + board['4b'] + '|' + board['4c'] + '|' + board['4d'] + '|' + board['4e'] + '|' + board['4f'] + '|' + board['4g'] + '|' + board['4h'])
    print('  --+--+--+--+--+--+--+--')
    print('3 ' + board['6a'] + '|' + board['3b'] + '|' + board['3c'] + '|' + board['3d'] + '|' + board['3e'] + '|' + board['3f'] + '|' + board['3g'] + '|' + board['3h'])
    print('  --+--+--+--+--+--+--+--')
    print('2 ' + board['2a'] + '|' + board['2b'] + '|' + board['2c'] + '|' + board['2d'] + '|' + board['2e'] + '|' + board['2f'] + '|' + board['2g'] + '|' + board['2h'])
    print('  --+--+--+--+--+--+--+--')
    print('1 ' + board['1a'] + '|' + board['1b'] + '|' + board['1c'] + '|' + board['1d'] + '|' + board['1e'] + '|' + board['1f'] + '|' + board['1g'] + '|' + board['1h'])
    
    
printBoard(deck)

while True:
    figure = str(input('Откуда ход: '))
    move = str(input('Куда ход: '))

    deck[f'{move}'] = deck[f'{figure}']
    
    deck[f'{figure}'] = '  '

    printBoard(deck)
