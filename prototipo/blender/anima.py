"""Anima uma cena.  blender -b --factory-startup -P anima.py -- <cena> <v|h> <pasta> [quadro único]"""
import os, sys, math, random, runpy
aqui = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, aqui)
sys.dont_write_bytecode = True
import comum, bpy
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:]
n, formato, pasta = int(a[0]), a[1], a[2]
FPS = 24
QUADROS = FPS if n == 5 else FPS + 4        # 4 quadros a mais para a passagem

g = runpy.run_path(os.path.join(aqui, f"cena{n}.py"))
col, cena = comum.col, comum.cena
random.seed(100 + n)

# em pé: 9:19,5 (celular alto), lente mais aberta para nada ser cortado; deitado: 16:9
largura, altura, lente = (720, 1560, 57) if formato == "v" else (1280, 720, 77)
cam = comum.preparar(96, g.get("FUNDO", "6B5446"))
cena.render.resolution_x, cena.render.resolution_y = largura, altura
cena.render.use_persistent_data = True
cam.data.lens = lente
alvo = Vector((0, -.1, .60 if formato == "h" else .55))
foco = Vector(g.get("FOCO", (.2, -.62, .35)))
if "ajustar_camera" in g:           # cena com câmera própria (casamento)
    g["ajustar_camera"](cam)
    cam.data.lens = 52 if formato == "v" else 64
    if formato == "h":              # tela larga corta em cima e embaixo: casal mais baixo
        for o in g["CASAL"]:
            o.location.z -= .4
    alvo = Vector((0, -.35, .72))
partida = cam.location - alvo


def vapor(x, y, z):
    """Fitas quase transparentes, com ruído que sobe: vapor sem o custo de volume."""
    for k in range(3):
        m = bpy.data.materials.new("vapor")
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        novo = nt.nodes.new
        uv = novo("ShaderNodeTexCoord")
        mapa = novo("ShaderNodeMapping")
        mapa.inputs["Scale"].default_value = (5, 2.4, 1)
        nz = novo("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 1.4
        sep = novo("ShaderNodeSeparateXYZ")
        mat = lambda op, x1, x2=None: _mat(nt, op, x1, x2)
        nt.links.new(uv.outputs["UV"], mapa.inputs["Vector"])
        nt.links.new(mapa.outputs["Vector"], nz.inputs["Vector"])
        nt.links.new(uv.outputs["UV"], sep.inputs[0])
        lado = mat("SINE", mat("MULTIPLY", sep.outputs["X"], math.pi))
        sobe = mat("SINE", mat("MULTIPLY", sep.outputs["Y"], math.pi))
        fios = mat("MAXIMUM", mat("SUBTRACT", nz.outputs["Fac"], .47), 0)
        alfa = mat("MULTIPLY", mat("MULTIPLY", fios, .9), mat("POWER", mat("MULTIPLY", lado, sobe), 2))
        transp, luz, mix, saida = novo("ShaderNodeBsdfTransparent"), novo("ShaderNodeEmission"), \
            novo("ShaderNodeMixShader"), novo("ShaderNodeOutputMaterial")
        luz.inputs["Color"].default_value = (1, .93, .85, 1)
        nt.links.new(alfa, mix.inputs[0])
        nt.links.new(transp.outputs[0], mix.inputs[1])
        nt.links.new(luz.outputs[0], mix.inputs[2])
        nt.links.new(mix.outputs[0], saida.inputs[0])

        def f(t, s, k=k):
            w = (s - .5) * (.20 + .25 * t)
            return (x + w + .07 * math.sin(t * 5 + k * 2.1) + (k - 1) * .06, y + (k - 1) * .05, z + t * .95)
        verts, faces = comum.grade(30, 8, f)
        o = comum.objeto("vapor", verts, faces, m)
        o.visible_shadow = False
        uvs = o.data.uv_layers.new()
        for laco in o.data.loops:
            i, j = divmod(laco.vertex_index, 8)
            uvs.data[laco.index].uv = (j / 7, i / 29)
        mapas.append((mapa, k))


def _mat(nt, op, x1, x2):
    no = nt.nodes.new("ShaderNodeMath")
    no.operation = op
    for i, v in enumerate((x1, x2)):
        if v is None:
            continue
        if isinstance(v, (int, float)):
            no.inputs[i].default_value = v
        else:
            nt.links.new(v, no.inputs[i])
    return no.outputs[0]


def chuva(materiais, quantos, caixa_x, caixa_y, topo, raios, queda):
    pecas = []
    for _ in range(quantos):
        p = Vector((random.uniform(*caixa_x), random.uniform(*caixa_y), random.uniform(.25, topo)))
        o = comum.bola(p, raios, bpy.data.materials[random.choice(materiais)], 0, 1, 1)
        pecas.append((o, p, random.uniform(0, 6), queda * random.uniform(.7, 1.3)))
    return pecas


mapas, caindo = [], []
if n == 1:
    vapor(-.55, .85, .52)
elif n == 4:
    vapor(-.50, .95, .52)
elif n == 2:
    caindo = chuva(["confB8553A", "confE9B45A", "conf8FA58A", "confFFF9F0"], 46, (-1.2, 1.2), (-.9, .9), 2.6,
                   (.032, .022, .004), .75)
elif n == 3:
    caindo = chuva(["petala", "petalar"], 16, (-1.3, 1.3), (0, 1.4), 2.5, (.075, .052, .008), .45)
elif n == 5:
    caindo = chuva(["farinha"], 260, (-.9, .8), (-.9, .2), 1.7, (.005, .005, .005), .22)

chamas = [o for o in col.objects if o.name.startswith("chama")]
pontos = [o for o in col.objects if o.type == "LIGHT" and o.data.type == "POINT"]

for q in ([int(a[3])] if len(a) > 3 else range(QUADROS)):
    t = q / FPS
    k = 1 - (1 - min(1, q / (FPS + 4))) ** 2          # aproximação que desacelera
    cam.location = alvo + partida * (1.055 - .075 * k)
    cam.data.dof.focus_distance = (foco - cam.location).length
    for i, o in enumerate(chamas):
        v = math.sin(t * 23 + i * 2) * .5 + math.sin(t * 37 + i * 5) * .5
        o.scale = (1 - .08 * v, 1 - .08 * v, 1 + .16 * v)
        o.rotation_euler.y = .09 * math.sin(t * 11 + i)
        pontos[i].data.energy = 3 * (1 + .25 * v)
    for mapa, i in mapas:
        mapa.inputs["Location"].default_value = (i * 3.7, -t * 1.9, t * .35)
    for o, p, fase, vel in caindo:
        o.location = (p.x + .06 * math.sin(t * 4 + fase), p.y, p.z - vel * t)
        o.rotation_euler = (fase + t * 3, t * 2 + fase, fase)
    cena.render.filepath = os.path.join(pasta, f"{q:03d}.png")
    bpy.ops.render.render(write_still=True)
print("OK", n, formato)
