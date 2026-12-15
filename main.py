import os

# Reusable same-face formula: lock face, style and light; change only the slots.
LINES = [
    "SAME-FACE FORMULA: paste verbatim; change only [slots].",
    "FACE [NAME=Mara Vale,34]: oval face, wide-set amber eyes, straight dark brows, scar through left brow, narrow nose, full lower lip, chin dimple, olive skin+pores, black bob/blunt fringe, fixed hairline. Never age/slim/beautify.",
    "STYLE+LIGHT: 35mm photo; muted teal/amber/cream only; soft grain, matte skin; key camera-left 45°/3200K, faint amber rim right; no neon/flash/filter/extra people.",
    'TEMPLATE: "[FACE] in [SCENE=rainy bookshop], [POSE=over-shoulder glance], [WARDROBE=rust coat], [CAMERA=50mm waist-up]; [STYLE+LIGHT]; Negative: different woman, changed age/eyes/hair, plastic skin, new palette."',
    "SCENES: 1 Mara/rust coat/rainy bookshop. 2 Mara/same scar+bob/dawn ferry, teal sea. 3 Mara/same face/night market, cream lanterns. All 3200K key-left, same palette/grain.",
    "CHECK—any NO=regenerate: scar/eye-spacing/bob identical? age/skin held? light left/3200K? no palette creep? eyes/hands clean? Reuse for anyone: swap FACE block only.",
]
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(LINES))
