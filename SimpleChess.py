deck = {'l' : ['  ', ' 1', ' 2', ' 3', ' 4', ' 5', ' 6', ' 7', ' 8'],
        '8' : [' 8', 'Rb', 'Nb', 'Bb', 'Qb', 'Kb', 'Bb', 'Nb', 'Rb'],
        '7' : [' 7', 'Pb', 'Pb', 'Pb', 'Pb', 'Pb', 'Pb', 'Pb', 'Pb'],
        '6' : [' 6', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  '],
        '5' : [' 5', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  '],
        '4' : [' 4', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  '],
        '3' : [' 3', '  ', '  ', '  ', '  ', '  ', '  ', '  ', '  '],
        '2' : [' 2', 'Pw', 'Pw', 'Pw', 'Pw', 'Pw', 'Pw', 'Pw', 'Pw'],
        '1' : [' 1', 'Rw', 'Nw', 'Bw', 'Qw', 'Kw', 'Bw', 'Nw', 'Rw']}

move1 = []
move2 = []

while True:
    figure = str(input('Откуда ход: '))
    move = str(input('Куда ход: '))

    for num in figure:
        move1.append(int(num))

    for num in move:
        move2.append(int(num))

    key = move1[0]
    value = move1[1]

    key1 = move2[0]
    value1 = move2[1]

    deck[f'{key1}'][value1] = deck[f'{key}'][value]
    deck[f'{key}'][value] = '  '

    move1 = []
    move2 = []

    for keys, values in deck.items():
        print(values)
   
