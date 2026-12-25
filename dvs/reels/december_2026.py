import sys, os
from reel_engine import build
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'beeld') + '/'; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'output') + '/'
S = lambda src, t0, t1, a, b, **k: dict(src=B + src, t0=t0, t1=t1, a=a, b=b, **k)
C = lambda t0, t1, *r, **k: dict(t0=t0, t1=t1, regels=r, **k)
T = lambda t0, t1, *r, **k: dict(t0=t0, t1=t1, regels=r, stijl='sans', **k)
P = (650, 1155, 1300); Pz = (650, 1190, 1190)
G = (768, 1376, 1536); Gz = (768, 1400, 1440)
def pap(): build(OUT + 'dvs-papendrecht-trapafsluiting-reel.mp4', [
    S('pap-links.jpg', 0, 6.7, P, Pz), S('pap-dicht.jpg', 6.7, 12.5, Pz, P), S('pap-links.jpg', 12.5, 14.0, (640, 1200, 1230), (560, 1230, 1120)), S('pap-rechts.jpg', 14.0, 15.6, (660, 1200, 1230), (740, 1230, 1120)),
    S('pap-dicht.jpg', 15.6, 18.3, (560, 820, 820), (720, 900, 820)), S('pap-zij.jpg', 18.3, 21.1, P, Pz), S('pap-dicht.jpg', 21.1, 26.2, Pz, P)],
    [C(0, 3.4, 'Open trap?', 'Mooi, tot de winter.', kicker='Papendrecht'), C(3.5, 6.6, 'Warmte weg,', 'tocht erbij.'), C(6.9, 12.3, 'Twee schuifdeuren,', 'één vast paneel.', kicker='RAL 9005 structuur'),
     C(12.6, 14.0, 'Links', 'naar beneden.'), C(14.1, 15.5, 'Rechts', 'naar boven.'), C(15.7, 18.2, 'Softclose,', 'sluit zacht.'), C(18.4, 21.0, 'Dicht,', 'en toch licht.'), C(21.2, 25.6, 'Tocht het bij jou?', 'deurenvanstaal.com', size=98)],
    25.1, 26.55, 31.8, voice=B + 'pap.mp3')
def gouda(): build(OUT + 'dvs-gouda-groene-schuifdeur-reel.mp4', [
    S('gouda-staand.jpg', 0, 6.4, G, (768, 1420, 1330)), S('gouda-detail.jpg', 6.4, 8.8, (520, 1080, 900), (640, 1080, 900)), S('gouda-detail.jpg', 8.8, 10.4, (850, 1390, 620), (850, 1370, 700)), S('gouda-detail.jpg', 10.4, 12.0, (420, 850, 720), (980, 850, 720)),
    S('gouda-staand.jpg', 12.0, 14.2, (768, 1430, 1300), Gz), S('gouda-detail.jpg', 14.2, 16.6, (1200, 1080, 1000), (1050, 1080, 1000)), S('gouda-staand.jpg', 16.6, 19.8, (768, 1400, 1100), (768, 1400, 820)), S('gouda-staand.jpg', 19.8, 25.6, (768, 1410, 1380), G)],
    [C(0, 2.9, 'Stalen deur?', 'Hoeft niet zwart.', kicker='Gouda'), C(3.0, 6.3, 'Dubbele schuifdeur', 'in het groen.'), C(6.5, 8.7, 'Twee vaste', 'zijlichten.'), C(8.9, 11.9, 'Greep en afdeklijst', 'in dezelfde kleur.'), C(12.1, 14.1, 'Eén geheel', 'met de kamer.'),
     C(14.3, 16.6, 'Dicht,', 'twee kamers.'), C(16.7, 19.7, 'En toch zicht', 'tot in de tuin.'), C(19.9, 24.9, 'Welke kleur', 'zou jij kiezen?')],
    24.45, 26.05, 31.2, voice=B + 'gouda.mp3')
def hal(): build(OUT + 'dvs-hal-schuifdeur-balustrade-reel.mp4', [
    S('hal-staand.jpg', 0, 2.6, G, (768, 1376, 1440)), S('hal-staand.jpg', 2.6, 5.4, (640, 1000, 1080), (860, 980, 1080)), S('hal-video.mov', 5.4, 8.2, (540, 960, 1080), (540, 960, 1000), **{'from': 0, 'speed': .8}),
    S('hal-staand.jpg', 8.2, 10.4, (950, 1600, 900), (950, 1590, 760)), S('hal-schuifdeur.jpg', 10.4, 13.4, (640, 900, 960), (560, 900, 900)), S('hal-doorkijk.jpg', 13.4, 15.6, (800, 1165, 1300), (850, 1165, 1150)), S('hal-staand.jpg', 15.6, 22.4, (768, 1330, 1380), G)],
    [C(0, 2.6, 'Eén hal,', 'twee keer staal.', kicker='Schuifdeur en balustrade'), C(2.8, 5.3, 'Boven:', 'balustrade met glas.'), C(5.5, 8.1, 'Zonder spijlen,', 'dus open en licht.'), C(8.4, 11.9, 'Beneden: schuifdeur', 'in dezelfde stijl.'), C(12.1, 15.5, 'Softclose,', 'sluit zacht.'), C(15.7, 17.9, 'Alles hoort', 'bij elkaar.'), C(18.0, 21.7, 'Ook verbouwen?', 'deurenvanstaal.com')],
    21.25, 22.75, 28.0, voice=B + 'hal.mp3')
K = dict(serif=False, music_vol=.8, fade_mus=4.2, xf=.45)
def pap_tt(): build(OUT + 'dvs-papendrecht-trapafsluiting-tiktok.mp4', [
    S('pap-links.jpg', 0, 2.7, P, (600, 1200, 1130)), S('pap-dicht.jpg', 2.7, 4.8, (650, 1190, 1130), P), S('pap-links.jpg', 4.8, 6.4, (640, 1200, 1230), (480, 1240, 960)), S('pap-rechts.jpg', 6.4, 8.0, (660, 1200, 1230), (820, 1240, 960)), S('pap-zij.jpg', 8.0, 11.2, P, Pz)],
    [T(0, 2.6, 'Stook je het trapgat', 'elke winter mee?'), T(2.8, 4.7, 'Twee schuifdeuren', '+ 1 vast paneel'), T(4.9, 6.3, 'Links: naar beneden'), T(6.5, 7.9, 'Rechts: naar boven'), T(8.1, 10.4, 'Softclose, helder glas', 'en de warmte blijft', size=76)], 10.2, 11.5, 15.4, **K)
def gouda_tt(): build(OUT + 'dvs-gouda-groene-schuifdeur-tiktok.mp4', [
    S('gouda-staand.jpg', 0, 2.2, G, (768, 1400, 1440)), S('gouda-detail.jpg', 2.2, 4.8, (560, 1080, 1000), (900, 1080, 1000)), S('gouda-detail.jpg', 4.8, 6.3, (850, 1390, 560), (850, 1370, 700)), S('gouda-detail.jpg', 6.3, 7.9, (420, 850, 720), (980, 850, 720)), S('gouda-staand.jpg', 7.9, 11.2, G, Gz)],
    [T(0, 2.1, 'Wie zegt dat staal', 'zwart moet zijn?'), T(2.3, 4.7, 'Wij maakten hem', 'groen'), T(4.9, 6.2, 'De grepen ook'), T(6.4, 7.8, 'En de afdeklijst'), T(8.0, 10.4, 'Welke kleur', 'kies jij?')], 10.2, 11.5, 15.4, **K)
def hal_tt(): build(OUT + 'dvs-hal-schuifdeur-balustrade-tiktok.mp4', [
    S('hal-staand.jpg', 0, 2.4, G, (768, 1376, 1420)), S('hal-video.mov', 2.4, 5.0, (540, 960, 1080), (540, 960, 1040), **{'from': 0, 'speed': 1}), S('hal-staand.jpg', 5.0, 6.6, (950, 1600, 1000), (950, 1590, 760)), S('hal-doorkijk.jpg', 6.6, 8.4, (800, 1165, 1300), (850, 1165, 1100)), S('hal-staand.jpg', 8.4, 11.2, (768, 1330, 1360), G)],
    [T(0, 2.3, 'Eén hal,', '2x staal'), T(2.5, 4.9, '1. Balustrade met', 'glas, zonder spijlen', size=76), T(5.1, 6.5, '2. Schuifdeur'), T(6.7, 8.3, 'Doorkijk tot buiten'), T(8.5, 10.4, 'Zelfde stijl,', 'boven en beneden')], 10.2, 11.5, 15.4, **K)
for n in sys.argv[1:]: globals()[n]()
