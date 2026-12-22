from ris import *
V = {}
V['N(сопрано) = 2(4x + x) = 10x'] = fig(
    bars([dict(name='басы', parts=[('', 1, '', 'x', GREEN)]), dict(name='альты', parts=[('', 4, '', '4x', GOLD)]),
          dict(name='сопрано', parts=[('', 10, '', '10x', BLUE)])], label='Три полосы: басы, альты и сопрано'),
    'Певцы хора: в каждом кирпичике x певцов.')
save(V, 'T1p-O-1')
