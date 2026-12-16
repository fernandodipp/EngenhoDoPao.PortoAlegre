"""Base comum das cinco cenas: materiais, malhas, luz, câmera e render."""
import bpy, bmesh, math, random, sys
from mathutils import Vector, noise

random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
cena = bpy.context.scene
col = cena.collection


def lin(hexa):
    """sRGB em hexadecimal para o espaço linear do Blender."""
    c = [int(hexa[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c] + [1]


# ---------- materiais ----------
def material(nome, cor, rug=.5, coat=0, sss=0, emissao=0):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(cor)
    b.inputs["Roughness"].default_value = rug
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = .15
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Scale"].default_value = .05
    if emissao:
        b.inputs["Emission Color"].default_value = lin(cor)
        b.inputs["Emission Strength"].default_value = emissao
    return m


def ruido(m, escala, detalhe=8, estica=(1, 1, 1), coords="Object"):
    nt = m.node_tree
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = estica
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = escala
    n.inputs["Detail"].default_value = detalhe
    n.inputs["Roughness"].default_value = .62
    nt.links.new(tc.outputs[coords], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], n.inputs["Vector"])
    return n.outputs["Fac"]


def rampa(m, fonte, paradas, destino="Base Color"):
    nt = m.node_tree
    r = nt.nodes.new("ShaderNodeValToRGB")
    els = r.color_ramp.elements
    while len(els) < len(paradas):
        els.new(.5)
    for e, (pos, cor) in zip(els, paradas):
        e.position, e.color = pos, lin(cor)
    nt.links.new(fonte, r.inputs["Fac"])
    nt.links.new(r.outputs["Color"], nt.nodes["Principled BSDF"].inputs[destino])


def relevo(m, fonte, forca, distancia=.02):
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = forca
    bp.inputs["Distance"].default_value = distancia
    nt.links.new(fonte, bp.inputs["Height"])
    if b.inputs["Normal"].is_linked:
        nt.links.new(b.inputs["Normal"].links[0].from_socket, bp.inputs["Normal"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])


# ---------- malhas ----------
def objeto(nome, verts, faces, mat, suave=True, subdiv=0):
    me = bpy.data.meshes.new(nome)
    me.from_pydata(verts, [], faces)
    me.update()
    if suave:
        me.shade_smooth()
    me.materials.append(mat)
    ob = bpy.data.objects.new(nome, me)
    col.objects.link(ob)
    if subdiv:
        s = ob.modifiers.new("s", "SUBSURF")
        s.levels = s.render_levels = subdiv
    return ob


def grade(nu, nv, fn, fechada_v=False):
    verts = [fn(i / (nu - 1), j / (nv if fechada_v else nv - 1)) for i in range(nu) for j in range(nv)]
    faces = []
    for i in range(nu - 1):
        for j in range(nv if fechada_v else nv - 1):
            a, b = i * nv + j, i * nv + (j + 1) % nv
            faces.append((a, a + nv, b + nv, b))
    return verts, faces


def torno(nome, perfil, mat, pos, passos=96):
    """Gira um perfil (raio, altura) em torno do eixo Z: louça."""
    def f(t, s):
        r, z = perfil[round(t * (len(perfil) - 1))]
        a = s * math.tau
        return (r * math.cos(a), r * math.sin(a), z)
    ob = objeto(nome, *grade(len(perfil), passos, f, True), mat, subdiv=2)
    ob.location = pos
    return ob


def tubo(nome, pontos, raio, mat):
    cu = bpy.data.curves.new(nome, "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = "3D", raio, 8, True
    sp = cu.splines.new("BEZIER")
    sp.bezier_points.add(len(pontos) - 1)
    for p, co in zip(sp.bezier_points, pontos):
        p.co, p.handle_left_type, p.handle_right_type = co, "AUTO", "AUTO"
    cu.materials.append(mat)
    ob = bpy.data.objects.new(nome, cu)
    col.objects.link(ob)
    return ob


def pao(pos, sx, sy, sz, mat):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1)
    for v in bm.verts:
        p = v.co.copy()
        corte = max(0, p.z) * max(0, math.sin(p.x * 7 + p.y * 2)) ** 12
        v.co *= 1 + noise.noise(p * 2.3) * .09 - corte * .09
        if v.co.z < -.45:
            v.co.z = -.45
    me = bpy.data.meshes.new("pao")
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    me.materials.append(mat)
    ob = bpy.data.objects.new("pao", me)
    col.objects.link(ob)
    ob.location, ob.scale = pos, (sx, sy, sz)
    ob.rotation_euler.z = random.uniform(-.4, .4)


def caixa(nome, centro, tam, mat, chanfro=.02):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=tam, verts=bm.verts)
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    ob = bpy.data.objects.new(nome, me)
    col.objects.link(ob)
    ob.location = centro
    if chanfro:
        b = ob.modifiers.new("b", "BEVEL")
        b.width, b.segments = chanfro, 3
    return ob


def madeira(nome, claro, escuro, rug):
    m = material(nome, claro, rug=rug)
    veio = ruido(m, 2.2, 12, (.35, 7, 7))
    rampa(m, veio, [(.3, escuro), (.46, claro), (.53, escuro), (.62, claro), (.75, escuro)])
    relevo(m, veio, .25, .015)
    relevo(m, ruido(m, 60, 3, (.2, 1, 1)), .2, .006)
    return m


def area(pos, alvo, forca, tam, cor):
    l = bpy.data.lights.new("a", "AREA")
    l.energy, l.size, l.color = forca, tam, lin(cor)[:3]
    o = bpy.data.objects.new("a", l)
    col.objects.link(o)
    o.location = pos
    o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()


def preparar(amostras=160, fundo="6B5446"):
    mundo = bpy.data.worlds.new("m")
    cena.world = mundo
    mundo.use_nodes = True
    mundo.node_tree.nodes["Background"].inputs["Color"].default_value = lin(fundo)
    mundo.node_tree.nodes["Background"].inputs["Strength"].default_value = .5

    cam = bpy.data.cameras.new("c")
    cam.lens = 66
    cam.sensor_fit = "VERTICAL"
    cam.sensor_height = 36
    c = bpy.data.objects.new("c", cam)
    col.objects.link(c)
    alvo = Vector((0, -.1, .55))
    c.location = (0.05, -6.0, 3.5)
    c.rotation_euler = (alvo - c.location).to_track_quat("-Z", "Y").to_euler()
    cam.dof.use_dof = True
    cam.dof.focus_distance = (Vector((.2, -.62, .35)) - c.location).length
    cam.dof.aperture_fstop = .28   # escala da cena: 1 unidade = 10 cm
    cena.camera = c

    # ---------- render ----------
    cena.render.engine = "CYCLES"
    pref = bpy.context.preferences.addons["cycles"].preferences
    pref.compute_device_type = "OPTIX"
    pref.get_devices()
    for d in pref.devices:
        d.use = d.type == "OPTIX"
    cena.cycles.device = "GPU"
    cena.cycles.samples = amostras
    cena.cycles.use_denoising = True
    cena.view_settings.view_transform = "AgX"
    cena.view_settings.look = "AgX - Medium High Contrast"
    cena.render.image_settings.file_format = "PNG"
    return c


def fotografar(saida, amostras=160, escala=100, fundo="6B5446", ajuste=None):
    cam = preparar(amostras, fundo)
    if ajuste:
        ajuste(cam)
    cena.render.resolution_x, cena.render.resolution_y = 1080, 1920
    cena.render.resolution_percentage = escala
    cena.render.filepath = saida
    bpy.ops.render.render(write_still=True)
    print("OK", saida)


# ---------- peças repetidas ----------
def vec(*v):
    return Vector(v if len(v) == 3 else v[0])


def mesa(claro="8A5530", escuro="4A2814", rug=.42):
    m = madeira("tampo", claro, escuro, rug)
    for i, y in enumerate((-2.1, -1.26, -.42, .42, 1.26)):
        caixa(f"tabua{i}", (i * .7 - 1.4, y, -.1), (9, .83, .2), m, .012)


def tecido(nome, cor, rug=.85):
    m = material(nome, cor, rug=rug)
    relevo(m, ruido(m, 40, 2, (1, 9, 1)), .5, .008)
    relevo(m, ruido(m, 40, 2, (9, 1, 1)), .5, .008)
    return m


def pano(mat, pos, lx, ly, giro=0, ruga=.05):
    def f(t, s):
        x, y = (t - .5) * lx, (s - .5) * ly
        return (x, y, .012 + max(0, noise.noise(Vector((x * 2.2, y * 1.4, 0)))) * ruga)
    o = objeto("pano", *grade(90, 90, f), mat)
    o.location, o.rotation_euler.z = pos, giro
    s = o.modifiers.new("e", "SOLIDIFY")
    s.thickness, s.offset = .018, 1
    return o


def bola(pos, raios, mat, amassado=0, freq=3, subd=4, giro=(0, 0, 0)):
    """Esfera deformada: salgado, docinho, migalha, balão."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=subd, radius=1)
    semente = Vector((random.uniform(-9, 9), random.uniform(-9, 9), random.uniform(-9, 9)))
    for v in bm.verts:
        v.co *= 1 + noise.noise(v.co * freq + semente) * amassado
    me = bpy.data.meshes.new("bola")
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    me.materials.append(mat)
    o = bpy.data.objects.new("bola", me)
    col.objects.link(o)
    o.location, o.scale, o.rotation_euler = pos, raios, giro
    return o


def migalhas(mat, centro, rmin, rmax, z, n=60):
    for _ in range(n):
        a, r = random.uniform(0, math.tau), random.uniform(rmin, rmax)
        d = random.triangular(.004, .022, .007)
        bola((centro[0] + r * math.cos(a), centro[1] + r * math.sin(a) * .8, z + d * .3),
             (d * random.uniform(.8, 1.8), d, d * random.uniform(.3, .7)), mat, .7, 2.5, 2,
             (0, 0, random.uniform(0, 3.1)))


def louca(cor="F1EADF"):
    return material("louca", cor, rug=.12, coat=.6)


def prato(pos, r, mat):
    return torno("prato", [(x * r, z) for x, z in ((0, .02), (.62, .02), (.74, .03), (.98, .10), (1, .115),
                 (.98, .125), (.93, .12), (.72, .065), (0, .065))], mat, pos)


def cafe_liquido():
    m = material("cafe", "2A1206", rug=.06)
    nt = m.node_tree
    tc = nt.nodes.new("ShaderNodeTexCoord")
    xy = nt.nodes.new("ShaderNodeVectorMath")
    xy.operation = "MULTIPLY"
    xy.inputs[1].default_value = (1, 1, 0)
    nt.links.new(tc.outputs["Object"], xy.inputs[0])
    d = nt.nodes.new("ShaderNodeVectorMath")
    d.operation = "LENGTH"
    nt.links.new(xy.outputs[0], d.inputs[0])
    s = nt.nodes.new("ShaderNodeMath")
    s.operation = "MULTIPLY_ADD"
    s.inputs[1].default_value = .22
    nt.links.new(ruido(m, 9, 10), s.inputs[0])
    nt.links.new(d.outputs["Value"], s.inputs[2])
    rampa(m, s.outputs[0], [(.24, "1E0D04"), (.40, "3B1B08"), (.46, "7A431A"), (.50, "B98049")])
    return m


def xicara(pos, mat, liquido):
    p = vec(pos)
    torno("pires", [(0, .02), (.34, .02), (.40, .025), (.66, .085), (.69, .095), (.68, .11),
                    (.64, .11), (.40, .055), (0, .055)], mat, p)
    torno("xicara", [(0, .06), (.24, .06), (.25, .09), (.27, .11), (.36, .20), (.41, .36), (.43, .56),
                     (.425, .575), (.41, .575), (.40, .555), (.385, .38), (.33, .22), (.22, .15), (0, .14)],
          mat, p)
    tubo("asa", [p + vec(q) for q in ((.38, -.04, .47), (.60, -.07, .46), (.64, -.075, .32),
                                      (.50, -.06, .21), (.33, -.035, .20))], .042, mat)
    torno("liquido", [(r, .505) for r in (0, .1, .2, .3, .36, .39, .402)], liquido, p)


def metal(nome, cor, rug=.18):
    m = material(nome, cor, rug=rug)
    m.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 1
    return m


def sala(cor, rug=.9):
    """Parede do fundo, que o desfoque transforma em ambiente."""
    m = material("parede", cor, rug=rug)
    relevo(m, ruido(m, 6, 6), .4, .08)
    caixa("parede", (0, 5.2, 2), (16, .2, 12), m, 0)


def luzes(quente="FFD6A0", frio="DCE6F5", forca=1.0):
    area((3.4, .9, 2.6), (0, -.3, 0), 230 * forca, 1.1, quente)
    area((-3.2, -2.2, 2.4), (0, 0, 0), 45 * forca, 3.0, frio)
    area((.6, 2.6, 2.2), (0, -.2, .2), 90 * forca, .8, "FFC579")
