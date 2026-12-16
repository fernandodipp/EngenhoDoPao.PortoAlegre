"""blender -b --factory-startup -P render.py -- <cena 1..5> <saida.png> [amostras] [escala%]"""
import os, sys, runpy
aqui = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, aqui)
sys.dont_write_bytecode = True
import comum

a = sys.argv[sys.argv.index("--") + 1:]
n = int(a[0])
g = runpy.run_path(os.path.join(aqui, f"cena{n}.py"))
comum.fotografar(a[1], int(a[2]) if len(a) > 2 else 160, int(a[3]) if len(a) > 3 else 100,
                 g.get("FUNDO", "6B5446"), g.get("ajustar_camera"))
