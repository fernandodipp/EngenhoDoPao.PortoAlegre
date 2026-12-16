"""5. O pão de todo dia: pães franceses na tábua e no cesto, trigo e farinha."""
from comum import *

FUNDO = "6B5040"
mesa("7A4C2C", "3E2212", .5)

farinha = material("farinha", "F6F0E4", rug=.9)

# pão francês: cor vinda de um atributo (0 = miolo da pestana, 1 = casca bem assada)
casca = material("casca", "D99A45", rug=.48, coat=.08, sss=.12)
nt = casca.node_tree
at = nt.nodes.new("ShaderNodeAttribute")
at.attribute_name = "assado"
mistura = nt.nodes.new("ShaderNodeMath")
mistura.operation = "MULTIPLY_ADD"
mistura.inputs[1].default_value = .9
nt.links.new(ruido(casca, 2.4, 8), mistura.inputs[0])
menos = nt.nodes.new("ShaderNodeMath")
menos.operation = "SUBTRACT"
menos.inputs[1].default_value = .45
nt.links.new(at.outputs["Fac"], menos.inputs[0])
nt.links.new(menos.outputs[0], mistura.inputs[2])
rampa(casca, mistura.outputs[0], [(.02, "F6E2AE"), (.30, "EDBB62"), (.55, "D38B31"), (.82, "A95B18"), (1, "7A3A0E")])
relevo(casca, ruido(casca, 9, 8), .45, .035)
relevo(casca, ruido(casca, 34, 4), .4, .012)


def frances(pos, comp, giro=0, incl=0):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=7, radius=1)
    valores = []
    semente = vec(random.uniform(-9, 9), random.uniform(-9, 9), random.uniform(-9, 9))
    for v in bm.verts:
        p = v.co.copy()
        x, y, z = p
        # pontas cheias e arredondadas, barriga no meio
        perfil = max(0, 1 - abs(x) ** 3.2) ** .5 / max(.08, math.sqrt(max(0, 1 - x * x)))
        perfil = min(perfil, 1.7) * (1 - .12 * x * x)
        y *= perfil
        z *= perfil
        assado = .62 + .2 * max(0, z) + .25 * max(0, abs(x) - .7)
        if p.z > .2 and abs(x) < .86:
            fecho = (1 - (x / .86) ** 2) ** .7
            d = y - .10 * x - .03 * math.sin(x * 9)
            meia = .27 * fecho
            if abs(d) < meia:                      # pestana aberta: miolo claro
                k = 1 - (d / meia) ** 2
                z -= .17 * k ** .5 * fecho
                assado = .22 + .30 * (1 - k)
                z += .03 * noise.noise(vec(x * 14, d * 30, 0))
            else:
                borda = math.exp(-((abs(d) - meia - .05) / .065) ** 2) * fecho
                alta = 1 if d > 0 else .3          # um lado levanta: a "orelha"
                z += .17 * borda * alta
                assado += .42 * borda * alta
        z += noise.noise(p * 2.2 + semente) * .05
        if z < -.55:
            z = -.55 + (z + .55) * .15
        v.co = (x, y, z)
        valores.append(min(1, max(0, assado)))
    me = bpy.data.meshes.new("frances")
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    me.materials.append(casca)
    a = me.attributes.new("assado", "FLOAT", "POINT")
    a.data.foreach_set("value", valores)
    o = bpy.data.objects.new("frances", me)
    col.objects.link(o)
    larg = comp * .25
    o.location = (pos[0], pos[1], pos[2] + larg * .56)
    o.scale = (comp / 2, larg, larg * .95)
    o.rotation_euler = (incl, 0, giro)
    return o


tabua = madeira("tabuacorte", "C08A55", "8A5A30", .5)
caixa("tabua", (.02, -.52, .045), (1.85, 1.35, .09), tabua, .035)
# três na frente, sobre a tábua
frances((-.34, -.34, .09), 1.25, .42, .34)
frances((.36, -.68, .09), 1.15, -.55, .34)
frances((-.36, -.90, .09), 1.05, -.08, .30)

# cesto de vime com mais pães atrás
vime = material("vime", "A8713A", rug=.55)
rampa(vime, ruido(vime, 5, 4), [(.38, "7A4A20"), (.55, "B98243"), (.7, "D3A465")])
CX, CY = -.38, .62


def elipse(a, rx, ry, z):
    return (CX + rx * math.cos(a), CY + ry * math.sin(a), z)


for i in range(8):  # voltas trançadas
    z = .03 + i * .06
    rx, ry = .66 + i * .022, .42 + i * .018
    pts = [elipse(k / 96 * math.tau, rx * (1 + .025 * math.sin(k / 96 * math.tau * 24 + i * math.pi)),
                  ry * (1 + .025 * math.sin(k / 96 * math.tau * 24 + i * math.pi)), z) for k in range(97)]
    tubo("volta", pts, .033, vime)
for k in range(24):
    a = k / 24 * math.tau
    tubo("montante", [elipse(a, .66, .42, 0), elipse(a, .84, .56, .50)], .02, vime)
tubo("boca", [elipse(k / 64 * math.tau, .85, .57, .50) for k in range(65)], .055, vime)
for x, y, z, c, g, i in ((-.62, .55, .12, 1.0, 1.25, 0), (-.16, .58, .12, 1.05, 1.75, 0), (-.42, .74, .34, 1.0, .35, .25),
                         (-.30, .48, .42, .95, -.45, -.15), (-.68, .66, .36, .9, 1.0, .1), (.02, .68, .34, .85, 1.3, 0)):
    frances((x, y, z), c, g, i)

# saco de papel pardo
papel = material("papel", "B98E5E", rug=.85)
relevo(papel, ruido(papel, 3, 5), .6, .07)


def saco(t, s):
    a = s * math.tau
    c, n = math.cos(a), math.sin(a)
    x = .48 * math.copysign(abs(c) ** .4, c)
    y = .28 * math.copysign(abs(n) ** .4, n) * (1 - .25 * t)
    z = t * .95 + (.05 * math.sin(a * 17) if t == 1 else 0)
    k = noise.noise(Vector((x * 3, y * 3, z * 2.5))) * .06 * t
    return (x + k, y + k, z)


o = objeto("saco", *grade(40, 160, saco, True), papel, suave=False)
o.location, o.rotation_euler.z = (.78, .62, 0), -.25

# trigo, como no logo
trigo = material("trigo", "D99A2B", rug=.55)
for base, ponta in (((.50, .60, .6), (.32, .42, 1.30)), ((.70, .62, .6), (.66, .40, 1.45)),
                    ((.90, .62, .6), (.98, .42, 1.26))):
    b, p = vec(base), vec(ponta)
    tubo("haste", [b, b.lerp(p, .5) + vec(.02, 0, 0), p], .012, trigo)
    d = (p - b).normalized()
    lado = d.cross(vec(0, 1, 0)).normalized()
    for i in range(11):
        c = p + d * (i * .045) + lado * (.035 if i % 2 else -.035)
        giro = (d + lado * (.5 if i % 2 else -.5)).to_track_quat("Z", "Y").to_euler()
        bola(c, (.032, .032, .075), trigo, .06, 2, 3, giro)
        tubo("barba", [c + d * .05, c + d * .26 + lado * (.05 if i % 2 else -.05)], .0022, trigo)

for _ in range(1400):
    x, y = random.gauss(.05, .62), random.gauss(-.95, .24)
    z = .092 if -.90 < x < .94 and -1.19 < y < .15 else .002
    bola((x, y, z), (random.uniform(.003, .011),) * 2 + (.002,), farinha, 0, 1, 1)
sala("8E5A45")
prat = madeira("prat", "5A3620", "2E1B10", .55)
for z in (-.75, .55, 1.95):
    caixa("p", (-.9, 4.75, z), (4.6, .8, .12), prat)
    x = -3.0
    while x < 1.2:
        larg = random.uniform(.28, .46)
        frances((x + larg, 4.6, z + .05), larg * 2.1, random.uniform(-.3, .3))
        x += larg * 2 + .08
luzes("FFD6A0", "DCE6F5")
area((1.6, -1.2, 2.0), (.7, .6, .7), 35, 1.5, "FFE6C4")
area((-1.0, 2.4, 3.4), (-.9, 5, .6), 130, 2.0, "FFD9B0")
