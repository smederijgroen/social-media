from base import *
GR=ramp(1080,1350,[(0,.9),(200,1),(700,1),(980,.6),(1350,.25)])
f=mul(door('1938',1080,1350,470,650,1120),GR)
T('BREDA',F('b',28),(240,214,170),72,960,track=7,shadow=8).draw(f)
T('3,40 meter',F('s',112),WHITE,72,1010,shadow=16).draw(f);T('stalen taatsdeur.',F('i',112),WHITE,72,1124,shadow=16).draw(f)
Image.fromarray(f).save('post-instagram.jpg',quality=94)
