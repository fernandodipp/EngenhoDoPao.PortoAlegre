"""2. Aniversário: bolo de chocolate com velas, brigadeiros e balões."""
from comum import *

FUNDO = "8A5E55"
mesa("A8744C", "6E4428", .4)
branca = louca()

# bolo sobre boleira
torno("boleira", [(0, 0), (.42, 0), (.45, .03), (.16, .09), (.12, .24), (.20, .33), (.86, .36), (.90, .40),
                  (.86, .42), (0, .42)], branca, (-.05, -.05, 0))
creme = material("creme", "F2D9B4", rug=.55, sss=.35)
relevo(creme, ruido(creme, 4, 3, (1, 1, 7)), .5, .04)
torno("massa", [(0, .42), (.66, .42), (.70, .45), (.70, 1.04), (.67, 1.08), (0, 1.08)], creme, (-.05, -.05, 0))
choco = material("choco", "3B1A0C", rug=.16, coat=.4)
relevo(choco, ruido(choco, 5, 3), .25, .03)
torno("cobertura", [(0, 1.075), (.68, 1.075), (.715, 1.085), (.725, 1.11), (.70, 1.145), (.55, 1.155),
                    (0, 1.16)], choco, (-.05, -.05, 0))
for i in range(30):  # escorridos
    a = i / 30 * math.tau + random.uniform(-.05, .05)
    d = vec(-.05 + .715 * math.cos(a), -.05 + .715 * math.sin(a), 1.10)
    q = d - vec(0, 0, random.triangular(.05, .42, .14))
    tubo("pingo", [d, q], .028, choco)
    bola(q, (.036, .036, .042), choco, 0, 1, 3)

cera = material("cera", "F7F1E6", rug=.4, sss=.4)
listra = material("listra", "B8553A", rug=.4)
chama = material("chama", "FFB347", emissao=18)
for x, y, m in ((-.42, -.05, cera), (-.22, -.32, listra), (.10, -.28, cera), (.28, .02, listra), (.02, .26, cera)):
    tubo("vela", [(x, y, 1.14), (x, y, 1.50)], .028, m)
    tubo("pavio", [(x, y, 1.50), (x, y, 1.54)], .005, choco)
    torno("chama", [(0, 0), (.026, .02), (.032, .045), (.018, .09), (0, .14)], chama, (x, y, 1.535), 24)
    l = bpy.data.lights.new("p", "POINT")
    l.energy, l.color, l.shadow_soft_size = 3, (1, .5, .18), .04
    o = bpy.data.objects.new("p", l)
    col.objects.link(o)
    o.location = (x, y - .04, 1.62)

# brigadeiros em forminhas
doce = material("brigadeiro", "2B1208", rug=.45)
granulado = material("granulado", "1C0B04", rug=.25)
forma = material("forminha", "E9B45A", rug=.55)
for cx, cy in ((-.70, -1.05), (-.28, -1.20), (.18, -1.08), (.62, -1.18), (.82, -.72)):
    def saia(t, s, cx=cx, cy=cy):
        a = s * math.tau
        r = (.13 + .07 * t) * (1 + .09 * t * math.sin(a * 22))
        return (cx + r * math.cos(a), cy + r * math.sin(a), .004 + .13 * t)
    objeto("forma", *grade(6, 176, saia, True), forma)
    bola((cx, cy, .18), (.165, .165, .155), doce, .04, 3, 4)
    for _ in range(150):
        v = vec(random.gauss(0, 1), random.gauss(0, 1), abs(random.gauss(0, 1))).normalized()
        p = vec(cx, cy, .18) + vec(v.x * .167, v.y * .167, v.z * .157)
        bola(p, (.022, .006, .006), granulado, 0, 1, 1, (random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(0, 6)))

for cor, n in (("B8553A", 26), ("E9B45A", 26), ("8FA58A", 22), ("FFF9F0", 18)):
    m = material("conf" + cor, cor, rug=.5)
    for _ in range(n):
        o = caixa("c", (random.uniform(-1.3, 1.3), random.uniform(-1.6, 1.2), .008), (.05, .03, .004), m, 0)
        o.rotation_euler.z = random.uniform(0, 3.1)

sala("9C6A5E")
for x, y, z, cor in ((-1.25, 3.6, .55, "B8553A"), (-.75, 4.4, 1.0, "E9B45A"), (1.25, 3.7, .75, "8FA58A"),
                     (.80, 4.5, .25, "DFA08C"), (-1.40, 4.6, -.45, "8FA58A")):
    bola((x, y, z), (.45, .45, .55), material("balao" + cor, cor, rug=.12, coat=.5), 0, 1, 4)
    tubo("fio", [(x, y, z - .55), (x + .1, y, z - 1.6)], .008, branca)
for i in range(16):
    x = -2.6 + i * .35
    bola((x, 4.6, 1.40 - .30 * math.sin(i / 15 * math.pi)), (.05,) * 3, material(f"lz{i}", "FFD27A", emissao=9), 0, 1, 2)
luzes("FFD2A0", "E8DCE6", .65)
