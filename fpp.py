from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController #vop kamera orang pertama

app = Ursina()

Sky()

DirectionalLight()

ground = Entity(
    model='plane', 
    scale=(20,1,20),
    color = color.green, 
    collider='box'
)

player = FirstPersonController( #sudut pandang orang pertama
    position = (0, 1, -5),
    speed = 5
)

player.gravity = 0.5 #gravitasi player

player.cursor.visible = True 

app.run()