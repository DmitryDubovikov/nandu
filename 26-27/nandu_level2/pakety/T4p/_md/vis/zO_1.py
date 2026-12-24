"""Условие T4p-O-1: первые 16 флажков на верёвке у причала. Цвета ставит программа по узору из 7 флажков."""
from ris import *

UZOR = 'КСКЖКСЖ'
COL = {'К': RED, 'С': BLUE, 'Ж': GOLD}
N, W = 16, 11
s = f"<path d='M-2 0H{N * W + 3}' fill='none' stroke='{INK}' stroke-width='0.7'/>"
for i in range(N):
    q = UZOR[i % len(UZOR)]
    x = i * W
    s += (f"<path d='M{x + 1:.2f} 0H{x + W - 1:.2f}L{x + W / 2:.2f} 13z' fill='{COL[q]}' fill-opacity='0.55' "
          f"stroke='{COL[q]}' stroke-width='0.5'/>")
    s += txt(x + W / 2, 5.4, q, LAB, 4.4, '700') + txt(x + W / 2, -2.4, i + 1, MUT, 4.5, '500')
s += txt(N * W + 7, 1.4, '…', MUT, 4.6)
V = {'Какого цвета флажок 1000?': fig(svg(s, N * W + 7, 13, 'Первые 16 флажков на верёвке', mw=640, y=-8),
                                      'К — красный флажок, С — синий, Ж — жёлтый.')}
save(V, 'T4p-O-1', '_md/T4p-O.md')
