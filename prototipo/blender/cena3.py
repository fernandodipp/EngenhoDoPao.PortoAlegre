"""3. Casamento: doces finos em close, o bolo atrás e os noivos desfocados ao fundo."""
from comum import *

FUNDO = "6E6A55"
FOCO = (0, -.95, .35)


def ajustar_camera(cam, alvo=(0, -.35, .72)):
    """Câmera mais baixa que a das outras cenas: os doces crescem e o fundo aparece."""
    a = vec(alvo)
    cam.location = (0, -5.0, 2.25)
    cam.rotation_euler = (a - cam.location).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = 60
    cam.data.dof.focus_distance = (vec(FOCO) - cam.location).length
    cam.data.dof.aperture_fstop = .40


mesa("9A7048", "5C3D22", .4)
pano(tecido("toalha", "E9E2D4"), (0, -.3, -.004), 4.6, 4.4, .05, .03)
branca = louca("F6F1E8")
ouro = metal("ouro", "E3B366", .2)
chantili = material("chantili", "F7F0E2", rug=.6, sss=.4)
relevo(chantili, ruido(chantili, 3, 3, (1, 1, 6)), .35, .03)
petala = material("petala", "F6E3D6", rug=.55, sss=.35)
petala_r = material("petalar", "E2A696", rug=.55, sss=.35)
folha = material("folha", "55744A", rug=.45)


def rosa(pos, raio, mat, giro=0):
    for k in range(20):
        q = k / 19
        a0 = k * 2.39996 + giro

        def f(t, s, q=q, a0=a0):
            larg = math.sin(math.pi * min(.92, t * .8 + .12))
            r = raio * (.10 + .34 * q + (.12 + .55 * q) * t ** 1.5) * (1 + .03 * math.cos((s - .5) * 9))
            a = a0 + (s - .5) * (2.6 - q * .9) * (.45 + .55 * larg)
            z = raio * (.78 - .48 * q) * t ** .75 - raio * .12 * q * max(0, t - .75) * 4
            return (r * math.cos(a), r * math.sin(a), z + raio * .05)
        o = objeto("petala", *grade(12, 14, f), mat, subdiv=1)
        o.location = pos
        e = o.modifiers.new("e", "SOLIDIFY")
        e.thickness = raio * .025


def folhas(x, y, z, n, r=.16):
    for _ in range(n):
        a = random.uniform(0, math.tau)
        bola((x + math.cos(a) * r, y + math.sin(a) * r, z), (.15, .065, .012), folha, .12, 2, 3,
             (random.uniform(-.3, .3), random.uniform(-.3, .3), a))


# ---------- bolo, atrás e à direita ----------
eixo = vec(.42, 1.35, 0)
torno("boleira", [(0, .02), (.32, .02), (.35, .05), (.11, .10), (.09, .20), (.16, .27), (.70, .29), (.72, .32),
                  (.68, .34), (0, .34)], branca, eixo)
base = .34
for r, h in ((.54, .38), (.39, .34), (.26, .30)):
    torno("andar", [(0, base), (r - .03, base), (r, base + .03), (r, base + h - .04), (r - .04, base + h),
                    (0, base + h)], chantili, eixo)
    for i in range(int(r * 100)):
        a = i / int(r * 100) * math.tau
        bola(eixo + vec(r * math.cos(a), r * math.sin(a), base + .024), (.022,) * 3, chantili, 0, 1, 2)
    base += h
rosa(tuple(eixo + vec(0, 0, base)), .18, petala)
folhas(eixo.x, eixo.y, base + .02, 4, .17)
rosa(tuple(eixo + vec(-.40, -.30, .74)), .14, petala_r, 2)
folhas(eixo.x - .40, eixo.y - .30, .74, 3, .12)

# ---------- doces finos em primeiro plano ----------
bandeja = vec(0, -.85, 0)
torno("bandeja", [(0, .10), (1.0, .10), (1.06, .12), (1.07, .15), (1.04, .16), (0, .14)], branca, bandeja)
torno("filete", [(1.045, .135), (1.082, .14), (1.078, .165), (1.045, .162)], ouro, bandeja)
torno("pe", [(0, 0), (.45, 0), (.47, .02), (.22, .06), (.22, .10), (0, .10)], branca, bandeja)

forma_b = material("forma_branca", "F3EBDD", rug=.6)
forma_o = metal("forma_ouro", "DDB56E", .38)
forma_r = material("forma_rosa", "E4B4A6", rug=.55, sss=.2)
branco = material("choc_branco", "F2E2BC", rug=.3, sss=.4)
leite = material("choc_leite", "6A3418", rug=.28, coat=.3)
glace = material("glace", "F8F2E6", rug=.18, coat=.5, sss=.3)
noz = material("noz", "9A5F2C", rug=.45)
relevo(noz, ruido(noz, 30, 3), 1, .03)
perola = material("perola", "F4EEE4", rug=.14, coat=.8)


def forminha(x, y, mat, z=.14, raio=.165, petalas=8):
    """Forminha de casamento: pétalas de papel abrindo em volta do doce."""
    def f(t, s):
        a = s * math.tau
        bico = abs(math.sin(a * petalas / 2)) ** .5
        r = raio * (.70 + .55 * t + .10 * t * t * bico)
        return (r * math.cos(a), r * math.sin(a), .006 + t * t * raio * (.35 + .62 * bico))
    o = objeto("forminha", *grade(10, 128, f, True), mat)
    o.location = (x, y, z)
    e = o.modifiers.new("e", "SOLIDIFY")
    e.thickness = .006
    torno("fundo", [(0, .008), (raio * .72, .008)], mat, (x, y, z), 48)


def trufa(x, y, mat, fio):
    forminha(x, y, forma_o)
    c = vec(x, y, .30)
    bola(c, (.15, .15, .14), mat, .025, 2.5, 5)
    giro = random.uniform(.5, 1.0)
    cg, sg = math.cos(giro), math.sin(giro)
    for d in (-.55, -.18, .18, .55):  # riscos paralelos de chocolate sobre o doce
        pontos = []
        meio = math.sqrt(1 - d * d) * .92
        for i in range(9):
            u = (i / 8 * 2 - 1) * meio
            z = math.sqrt(max(0, 1 - u * u - d * d))
            pontos.append(c + vec((u * cg - d * sg) * .157, (u * sg + d * cg) * .157, z * .147))
        tubo("fio", pontos, .0045, fio)


def camafeu(x, y):
    forminha(x, y, forma_b)
    bola((x, y, .265), (.16, .128, .095), glace, .012, 2, 5, (0, 0, .5))
    bola((x, y, .37), (.072, .05, .032), noz, .22, 3.5, 4, (0, 0, .5))


def perolado(x, y):
    forminha(x, y, forma_r)
    bola((x, y, .29), (.14,) * 3, glace, .02, 2, 5)
    for i in range(5):
        a = i / 5 * math.tau
        bola((x + .045 * math.cos(a), y + .045 * math.sin(a), .422), (.022,) * 3, perola, 0, 1, 3)
    bola((x, y, .437), (.028,) * 3, ouro, 0, 1, 3)


# três fileiras intercaladas; a da frente é a que fica em foco
perolado(-.22, -1.38); camafeu(.22, -1.42); trufa(.64, -1.28, branco, leite); trufa(-.64, -1.22, leite, branco)
camafeu(-.42, -.98); trufa(.02, -1.00, branco, leite); perolado(.45, -.90); camafeu(.82, -.82)
trufa(-.78, -.70, branco, leite); perolado(-.30, -.55); camafeu(.15, -.54); trufa(.56, -.45, leite, branco)

rosa((-.72, .42, .03), .22, petala, 1)
rosa((-.45, .60, .03), .15, petala_r, 3)
folhas(-.66, .46, .025, 8, .26)


def alianca(pos, incl):
    def f(t, s):
        a, b = t * math.tau, s * math.tau
        r = .12 + .02 * math.cos(b)
        return (r * math.cos(a), r * math.sin(a), .016 * math.sin(b))
    o = objeto("alianca", *grade(97, 24, f, True), ouro)
    o.location, o.rotation_euler = pos, incl


alianca((-.50, -.05, .035), (0, 0, 0))
alianca((-.36, -.09, .09), (0, -.55, .3))

# ---------- noivos, ao fundo (o desfoque faz o resto) ----------
antes = set(col.objects)
pele_n = material("pele_noiva", "D9A07C", rug=.5, sss=.5)
pele_g = material("pele_noivo", "B87C58", rug=.5, sss=.5)
cabelo_n = material("cabelo_noiva", "4A2A16", rug=.4)
cabelo_g = material("cabelo_noivo", "1E130C", rug=.45)
vestido = tecido("vestido", "F5F0E8", .5)
terno = tecido("terno", "26272E", .65)
camisa = material("camisa", "F4F1EA", rug=.6)
boca = material("boca", "A5524A", rug=.4)


def cabeca(c, pele, cabelo, vira):
    c = vec(c)
    bola(c, (.20, .20, .245), pele, 0, 1, 5)
    bola(c + vec(0, .045, .055), (.215, .215, .225), cabelo, .03, 3, 5)
    for lado in (-1, 1):
        bola(c + vec(lado * .072 + vira * .03, -.19, .02), (.022, .012, .014), cabelo_g, 0, 1, 2)
    bola(c + vec(vira * .035, -.21, -.035), (.024, .03, .045), pele, 0, 1, 3)
    bola(c + vec(vira * .03, -.188, -.11), (.05, .015, .014), boca, 0, 1, 2)
    tubo("pescoco", [c + vec(0, .02, -.17), c + vec(-vira * .02, .03, -.34)], .075, pele)


def corpo(x, y, perfil, mat, fundo=.6):
    o = torno("corpo", perfil, mat, (x, y, 0), 64)
    o.scale = (1, fundo, 1)


Y = 4.3
# noiva
nx = -1.02
corpo(nx, Y, [(0, -1.2), (.85, -1.2), (.55, -.2), (.25, .50), (.29, .85), (.33, 1.08), (.30, 1.12), (0, 1.13)], vestido)
corpo(nx, Y, [(0, 1.08), (.29, 1.08), (.36, 1.24), (.31, 1.36), (.10, 1.44), (0, 1.45)], pele_n, .55)
cabeca((nx + .04, Y - .03, 1.74), pele_n, cabelo_n, .5)
bola((nx - .06, Y + .17, 1.86), (.13, .13, .13), cabelo_n, .05, 3, 4)
veu = material("veu", "FFFFFF", rug=.9)
veu.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = .38


def cai(t, s):
    a = math.pi * (.08 + .84 * s)
    r = .20 + .42 * t + .03 * math.sin(s * 40) * t
    return (nx + .04 + r * math.cos(a), Y + .10 + r * .45 * math.sin(a), 1.96 - 1.25 * t)


objeto("veu", *grade(20, 60, cai), veu)
for lado in (-1, 1):
    tubo("braco", [(nx + lado * .31, Y, 1.27), (nx + lado * .42, Y - .12, .82), (nx + .05 * lado, Y - .34, .70)],
         .065, pele_n)
for dx, dz, m in ((0, .76, petala), (-.14, .68, petala_r), (.14, .68, petala_r), (0, .60, petala)):
    rosa((nx + dx, Y - .42, dz), .13, m, dx * 20)
# noivo
gx = -.26
corpo(gx, Y + .12, [(0, -1.2), (.34, -1.2), (.33, .2), (.34, .9), (.46, 1.30), (.44, 1.42), (.14, 1.55), (0, 1.56)],
      terno, .52)
cabeca((gx - .06, Y + .06, 1.88), pele_g, cabelo_g, -.5)
objeto("peito", [(gx - .15, Y - .14, 1.50), (gx + .15, Y - .14, 1.50), (gx, Y - .155, .98)], [(0, 1, 2)], camisa, False)
tubo("gravata", [(gx, Y - .17, 1.44), (gx, Y - .18, 1.12)], .028, terno)
for lado in (-1, 1):
    tubo("braco", [(gx + lado * .42, Y + .12, 1.33), (gx + lado * .50, Y + .05, .75), (gx + lado * .40, Y, .25)],
         .095, terno)
rosa((gx + .22, Y - .19, 1.28), .065, petala)

for o in set(col.objects) - antes:
    o.location.z -= .3
CASAL = list(set(col.objects) - antes)
sala("77745C")
for i in range(90):
    bola((random.uniform(-3, 3), random.uniform(4.2, 5.0), random.uniform(.6, 4.5)), (.028,) * 3,
         material(f"lz{i}", "FFD58A", emissao=random.uniform(10, 26)), 0, 1, 2)
luzes("FFE0B8", "EAEFF5", .72)
area((-2.2, 1.8, 2.8), (-.7, 4.3, 1.4), 70, 1.2, "FFE2BC")
