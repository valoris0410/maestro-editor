import bpy, sys
zp = sys.argv[sys.argv.index("--")+1]
print([o for o in dir(bpy.ops.mpfb) if "pack" in o.lower()])
bpy.ops.mpfb.load_pack(filepath=zp)
print("PACK OK")
