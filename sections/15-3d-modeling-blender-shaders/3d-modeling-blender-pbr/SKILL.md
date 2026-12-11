---
name: 3d-modeling-blender-pbr
description: 3D modeling, Blender Python (bpy) & Geometry Nodes, topology & non-manifold checks, UV unwrapping & texel density, PBR materials/skins/textures, character rigging & weights, GLB/FBX/USDZ export pipelines, Three.js/WebGPU, and GLSL shaders. Use for 3D models, skins, game assets, Blender automation, or real-time shaders.
---

# 3D Modeling, Blender (`bpy`), PBR Textures/Skins & Shaders

Production 3D asset & technical art reference + deterministic Python calculator (`scripts/3d_pipeline_calc.py`).

## Core 3D & Technical Art Standards

### 1. Topology & Mesh Hygiene
- **Quads over N-gons:** Keep deforming meshes (characters, skins, garments) 100% clean quads with edge loops around joints (elbows, knees, shoulders, eyes/mouth).
- **Game-ready checks:** Zero non-manifold edges, zero flipped face normals, zero overlapping coplanar faces, transforms applied (`Ctrl+A` scale = 1,1,1), pivot/origin placed intentionally (bottom-center for props, root at `(0,0,0)` for characters).
- **Scale:** 1 Blender unit = 1 meter (`GLTF/GLB` Y-up export, `FBX` game-engine scale verified).

### 2. UV Unwrapping, Texel Density & Skins
- **Texel Density:** $\text{TD} = \frac{\text{Texture Resolution (px)}}{\text{UV Island World Size (m)}}$ (typical: $512\text{–}1024\text{ px/m}$ for third-person characters/skins, $256\text{–}512\text{ px/m}$ for props).
- **UV Padding:** Leave $8\text{–}16\text{ px}$ gutter on $2048\text{–}4096$ maps to prevent mipmap bleeding across seams.
- **Texture Packing (ORM):** Pack Occlusion (R), Roughness (G), Metallic (B) into one linear texture to cut VRAM & draw calls by 66%.

### 3. PBR Metallic-Roughness & Shaders
- **Dielectrics vs Metals:** Dielectrics (wood, plastic, skin, fabric) have `Metallic = 0.0`; raw metals (gold, steel, copper) have `Metallic = 1.0` with bright Albedo (`0.5–0.98`); never put pure black `0.0` or pure white `1.0` in Albedo (`0.03–0.85` sRGB physical range).
- **Normal Maps:** Tangent-space OpenGL (`+Y`, Blender/Three.js/Unity) vs DirectX (`-Y`, Unreal — flip Green channel when converting!).
- **VRAM Texture Budget:** $\text{Uncompressed RGBA8 MB} = \frac{W \times H \times 4}{1024^2} \times 1.33$ (including mipmaps).

## Deterministic CLI
```bash
python scripts/3d_pipeline_calc.py texel --tex-px 2048 --uv-coverage 0.75 --world-m 1.8
python scripts/3d_pipeline_calc.py vram --width 4096 --height 4096 --channels 4 --count 6
python scripts/3d_pipeline_calc.py fov --focal-mm 50 --sensor-mm 36
```
