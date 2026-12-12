
import bpy

# Szene aufräumen
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

# Cube erzeugen
bpy.ops.mesh.primitive_cube_add(
    size=2,
    location=(0, 0, 1)
)

cube = bpy.context.object

# Eindeutiger Name
cube.name = "Hello_Blender_Cube"
cube.data.name = "Hello_Blender_Cube_Mesh"

# Material
mat = bpy.data.materials.new(name="Cube_Material")
mat.diffuse_color = (0.1, 0.4, 0.9, 1.0)
cube.data.materials.append(mat)

# Auswahl
bpy.ops.object.select_all(action="DESELECT")
cube.select_set(True)
bpy.context.view_layer.objects.active = cube

# Kontrolle
assert cube.name == "Hello_Blender_Cube"
assert cube.type == "MESH"

print("SUCCESS: Cube created!")
print("Object name:", cube.name)
print("Mesh name:", cube.data.name)
print("Location:", tuple(cube.location))
print("Dimensions:", tuple(cube.dimensions))
