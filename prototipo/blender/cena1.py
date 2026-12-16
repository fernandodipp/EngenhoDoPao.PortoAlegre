"""1. Coffee break: mesa de reunião, garrafa térmica, salgados e café."""
from comum import *

FUNDO = "7C8890"
mesa("9A6A44", "5E3B22", .3)
branca = louca()
cafe = cafe_liquido()
inox = metal("inox", "D6D3CD", .22)
preto = material("preto", "17171A", rug=.3)

# travessa com pães de queijo e coxinhas
prato((.08, -.55, 0), 1.0, branca)
queijo = material("queijo", "E3AE55", rug=.55, sss=.3)
rampa(queijo, ruido(queijo, 7, 9), [(.36, "A8631F"), (.5, "DDA449"), (.66, "F4D58C")])
relevo(queijo, ruido(queijo, 28, 6), .7, .03)
for x, y, z, r in ((-.45, -.45, .27, .23), (-.30, -.90, .26, .22), (-.04, -.55, .28, .24), (-.25, -.62, .60, .22),
                   (-.56, -.78, .24, .19)):
    bola((x, y, z), (r, r, r * .86), queijo, .09, 2.2, 5, (0, 0, random.uniform(0, 6)))
crosta = material("crosta", "C77A24", rug=.5)
rampa(crosta, ruido(crosta, 6, 8), [(.36, "8A4A12"), (.52, "C87C26"), (.7, "E4A546")])
relevo(crosta, ruido(crosta, 45, 3), 1, .03)
gota = [(0, 0), (.14, .01), (.215, .07), (.23, .15), (.20, .24), (.13, .33), (.07, .41), (.03, .47), (0, .49)]
for x, y, gx, gy in ((.36, -.82, .0, .0), (.60, -.45, .0, .12), (.30, -.30, -.1, 0), (.72, -.82, .12, .0)):
    o = torno("coxinha", gota, crosta, (x, y, .062), 40)
    o.rotation_euler = (gx, gy, 0)
migalha = material("migalha", "C98A3C", rug=.5)
migalhas(migalha, (.08, -.55), .55, .9, .068)

xicara((-.55, .85, 0), branca, cafe)

# garrafa térmica
g = (.66, .72, 0)
torno("corpo", [(0, 0), (.36, 0), (.39, .04), (.39, 1.15), (.34, 1.30), (.25, 1.36), (0, 1.36)], inox, g)
torno("tampa", [(0, 1.355), (.25, 1.355), (.26, 1.38), (.25, 1.52), (.20, 1.55), (0, 1.55)], preto, g)
torno("anel", [(.392, .10), (.40, .11), (.40, .15), (.392, .16)], preto, g)
tubo("alca", [vec(g) + vec(p) for p in ((.30, 0, 1.30), (.60, -.03, 1.20), (.64, -.03, .65), (.38, 0, .42))],
     .055, preto)

pano(tecido("linho", "33415A"), (1.05, -.85, 0), 1.0, 1.8, -.35)

# escritório ao fundo: janela com persiana
sala("66737C")
ceu = material("ceu", "DDEBF5", emissao=2.0)
caixa("vidro", (-1.1, 5.0, 2.4), (3.0, .05, 3.4), ceu, 0)
lamina = material("lamina", "C9C6BF", rug=.6)
for i in range(13):
    o = caixa("l", (-1.1, 4.85, .85 + i * .25), (3.0, .14, .03), lamina, .005)
    o.rotation_euler.x = .5
moldura = material("moldura", "2E3238", rug=.4)
for x in (-2.65, -1.1, .45):
    caixa("m", (x, 4.8, 2.4), (.09, .1, 3.5), moldura)
folha = material("folha", "4F6B42", rug=.5)
for _ in range(90):
    bola((random.gauss(1.6, .28), random.gauss(4.3, .2), random.gauss(1.1, .4)), (.2, .06, .11), folha, .2, 2, 2,
         (random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(0, 6)))
luzes("FFE9CC", "D6E4F5")
