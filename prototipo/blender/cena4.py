"""4. Pausa para o café."""
from comum import *

# ---------- croissant ----------
def croissant(pos, giro, escala):
    valores = []

    def f(t, s):
        u = t * 2 - 1
        a = s * math.tau
        # voltas da massa: degraus em V, cada um sobrepondo o seguinte
        fase = abs(u) * 3.6 - .30 * math.cos(a - .5) + .5
        k = fase % 1
        degrau = math.sin(math.pi * min(1, k * 1.04)) ** .28
        r = .36 * (max(0, 1 - abs(u) ** 2.1) ** .72 + .05) * (.84 + .19 * degrau + .05 * (1 - k))
        x = u * .86
        curva = -.46 * u * u
        y = curva + r * 1.08 * math.cos(a)
        z = r * .86 * math.sin(a)
        z = max(z, -r * .55) + r * .55
        p = Vector((x, y, z))
        n = noise.noise(p * 9) * .018 + noise.noise(p * 28) * .009 + noise.noise(p * 3.5) * .022
        p += Vector((0, math.cos(a), math.sin(a))) * n
        # 0 = fundo da dobra (massa clara), 1 = crista (bem assada)
        topo = max(0, math.sin(a)) ** .6
        valores.append(min(1, max(0, degrau ** 3 * (.25 + .75 * topo) + noise.noise(p * 5) * .28)))
        return p

    verts, faces = grade(420, 180, f, True)
    faces += [tuple(range(180)), tuple(range(419 * 180, 420 * 180))[::-1]]
    m = material("massa", "C8822F", rug=.47, coat=.12, sss=.3)
    nt = m.node_tree
    at = nt.nodes.new("ShaderNodeAttribute")
    at.attribute_name = "assado"
    rampa(m, at.outputs["Fac"], [(0, "F2CE86"), (.32, "DC9A42"), (.68, "A95A1B"), (1, "6E320E")])
    relevo(m, ruido(m, 11, 12, (.45, 4, 4)), .85, .045)     # fios folhados
    relevo(m, ruido(m, 48, 6), .6, .012)
    relevo(m, ruido(m, 3.2, 4, (6, 1, 1)), .5, .03)               # casca
    ob = objeto("croissant", verts, faces, m)
    a = ob.data.attributes.new("assado", "FLOAT", "POINT")
    a.data.foreach_set("value", valores)
    ob.location, ob.rotation_euler.z, ob.scale = pos, giro, (escala,) * 3


tabua = madeira("tampo", "8A5530", "4A2814", .42)
for i, y in enumerate((-2.1, -1.26, -.42, .42, 1.26)):
    t = caixa(f"tabua{i}", (i * .7 - 1.4, y, -.1), (9, .83, .2), tabua, .012)

# ---------- louça e café ----------
louca = material("louca", "F1EADF", rug=.12, coat=.6)
XIC = Vector((-.50, .95, 0))
torno("pires", [(0, .02), (.34, .02), (.40, .025), (.66, .085), (.69, .095), (.68, .11),
               (.64, .11), (.40, .055), (.0, .055)], louca, XIC)
torno("xicara", [(0, .06), (.24, .06), (.25, .09), (.27, .11), (.36, .20), (.41, .36), (.43, .56),
                (.425, .575), (.41, .575), (.40, .555), (.385, .38), (.33, .22), (.22, .15), (0, .14)],
      louca, XIC)
tubo("asa", [XIC + Vector(p) for p in ((.38, -.04, .47), (.60, -.07, .46), (.64, -.075, .32),
                                       (.50, -.06, .21), (.33, -.035, .20))], .042, louca)

cafe = material("cafe", "2A1206", rug=.06)
tc = cafe.node_tree.nodes.new("ShaderNodeTexCoord")
dist = cafe.node_tree.nodes.new("ShaderNodeVectorMath")
dist.operation = "LENGTH"
xy = cafe.node_tree.nodes.new("ShaderNodeVectorMath")
xy.operation = "MULTIPLY"
xy.inputs[1].default_value = (1, 1, 0)
cafe.node_tree.links.new(tc.outputs["Object"], xy.inputs[0])
cafe.node_tree.links.new(xy.outputs[0], dist.inputs[0])
soma = cafe.node_tree.nodes.new("ShaderNodeMath")
soma.operation = "MULTIPLY_ADD"
soma.inputs[1].default_value = .22
cafe.node_tree.links.new(ruido(cafe, 9, 10), soma.inputs[0])
cafe.node_tree.links.new(dist.outputs["Value"], soma.inputs[2])
rampa(cafe, soma.outputs[0], [(.24, "1E0D04"), (.40, "3B1B08"), (.46, "7A431A"), (.50, "B98049")])
torno("liquido", [(r, .505) for r in (0, .1, .2, .3, .36, .39, .402)], cafe, XIC)
bolha = material("bolha", "C99A62", rug=.08)
for _ in range(90):
    a, r = random.uniform(0, math.tau), random.uniform(.30, .375)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=random.uniform(.004, .012))
    me = bpy.data.meshes.new("b")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(bolha)
    o = bpy.data.objects.new("b", me)
    col.objects.link(o)
    o.location = XIC + Vector((r * math.cos(a), r * math.sin(a), .505))

# colher apoiada na frente do pires
inox = metal("inox", "D9D6D0")
tubo("cabo", [(-1.17, .50, .15), (-.82, .40, .13), (-.46, .42, .11)], .03, inox)
concha = torno("concha", [(0, 0), (.07, .005), (.11, .024), (.12, .042)], inox, (-.33, .43, .095), 48)
concha.scale = (1.4, .9, 1)

# prato e croissant
torno("prato", [(0, .02), (.62, .02), (.74, .03), (.98, .10), (1.0, .115), (.98, .125),
               (.93, .12), (.72, .065), (0, .065)], louca, (.20, -.62, 0))
croissant((.20, -.58, .06), .50, .78)

# guardanapo de linho
linho = material("linho", "A9503A", rug=.85)
relevo(linho, ruido(linho, 40, 2, (1, 9, 1)), .6, .008)
relevo(linho, ruido(linho, 40, 2, (9, 1, 1)), .6, .008)


def pano(t, s):
    x, y = (t - .5) * 1.25, (s - .5) * 1.9
    return (x, y, .012 + max(0, noise.noise(Vector((x * 2.2, y * 1.4, 0)))) * .05)


g = objeto("guardanapo", *grade(70, 100, pano), linho)
g.location, g.rotation_euler.z = (1.12, -.95, 0), -.3
s = g.modifiers.new("esp", "SOLIDIFY")
s.thickness, s.offset = .018, 1

# migalhas
migalha = material("migalha", "C98A3C", rug=.5, sss=.2)
migalhas(migalha, (.20, -.62), .50, .88, .068, 110)

# ---------- fundo: parede, prateleiras, pães, janela ----------
parede = material("parede", "8E5A45", rug=.9)
relevo(parede, ruido(parede, 6, 6), .5, .08)
caixa("parede", (0, 5.2, 2), (16, .2, 9), parede, 0)
prateleira = madeira("prat", "5A3620", "2E1B10", .55)
casca = material("casca", "B26A28", rug=.55, sss=.15)
rampa(casca, ruido(casca, 3, 8), [(.35, "6E3410"), (.52, "B87230"), (.68, "E5B469")])
relevo(casca, ruido(casca, 18, 6), .5, .05)
for z in (-.75, .55, 1.95, 3.35):
    caixa("p", (-1.5, 4.75, z), (3.6, .8, .12), prateleira)
    x = -3.0
    while x < -.1:
        larg = random.uniform(.3, .52)
        pao((x + larg, 4.6, z + .06 + larg * .34), larg, .34, larg * .68, casca)
        x += larg * 2 + .06
vidro_luz = material("janela", "FFE2AE", emissao=2.2)
moldura = material("moldura", "E9DCC6", rug=.5)
caixa("vao", (1.75, 5.05, 2.3), (2.0, .05, 3.2), vidro_luz, 0)
for dx in (-1.05, 0, 1.05):
    caixa("m", (1.75 + dx, 4.98, 2.3), (.1, .1, 3.35), moldura)
for z in (.68, 2.5, 3.92):
    caixa("m", (1.75, 4.98, z), (2.2, .1, .1), moldura)

area((3.4, .9, 2.6), (0, -.3, 0), 230, 1.1, "FFD6A0")    # sol da janela, lateral
area((-3.2, -2.2, 2.4), (0, 0, 0), 45, 3.0, "DCE6F5")    # rebatedor frio
area((.6, 2.6, 2.2), (0, -.2, .2), 90, .8, "FFC579")     # contraluz
area((-1.5, 2.4, 3.4), (-1.2, 5, .8), 130, 2.0, "FFD9B0")  # prateleiras

