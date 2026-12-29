from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import time

game = Ursina(title="Minecraft 0.1")
player = FirstPersonController()
sky = Sky()

player.jump_height = 1.6
player.jump_duration = 1.1
player.gravity = 0.4

normal_speed = 5
sprint_speed = 7

grass_texture = load_texture('assets/grass.png')
grass_break_sound = Audio("assets/sounds/grass.wav", autoplay=False)

dirt_texture = load_texture('assets/dirt.png')
grass_break_sound = Audio("assets/sounds/grass.wav", autoplay=False)

stone_texture = load_texture('assets/stone.png')
stone_break_sound = Audio("assets/sounds/stone.wav", autoplay=False)

cobbelstone_texture = load_texture('assets/cobbelstone.png')
stone_break_sound = Audio("assets/sounds/stone.wav", autoplay=False)

oak_texture = load_texture('assets/oak.png')
wood_break_sound = Audio("assets/sounds/wood.wav", autoplay=False)

wood_texture = load_texture('assets/wood.png')
wood_break_sound = Audio("assets/sounds/wood.wav", autoplay=False)

current_texture = grass_texture

def update():
    global current_texture
    if held_keys['1']:
        current_texture = grass_texture
    if held_keys['2']:
        current_texture = dirt_texture
    if held_keys['3']:
        current_texture = stone_texture
    if held_keys['4']:
        current_texture = cobbelstone_texture
    if held_keys['5']:
        current_texture = oak_texture
    if held_keys['6']:
        current_texture = wood_texture

    if held_keys['control']:
        player.speed = sprint_speed
    else:
        player.speed = normal_speed


class Voxel(Button):
    def __init__(self, position=(0, 0, 0), texture=grass_texture):
        super().__init__(
            parent=scene,
            model='cube',
            origin_y=0.5,
            position=position,
            color=color.white,
            texture=texture,
            highlight_color=color.light_gray,
        )
        self.block_texture = texture

    def input(self, key):
        if self.hovered:
            if key == 'right mouse down':
                Voxel(position=self.position + mouse.normal, texture=current_texture)
                if current_texture == grass_texture:
                    grass_break_sound.play()
                
                if current_texture == dirt_texture:
                    grass_break_sound.play()
                
                if current_texture == stone_texture:
                    stone_break_sound.play()
                                
                if current_texture == cobbelstone_texture:
                    stone_break_sound.play()

                if current_texture == oak_texture:
                    wood_break_sound.play()
                                                
                if current_texture == wood_texture:
                    wood_break_sound.play()

            if key == 'left mouse down':
                if self.block_texture == grass_texture:
                    grass_break_sound.play()

                if self.block_texture == dirt_texture:
                    grass_break_sound.play()

                if self.block_texture == stone_texture:
                    stone_break_sound.play()
                
                if self.block_texture == cobbelstone_texture:
                    stone_break_sound.play()

                if self.block_texture == oak_texture:
                    wood_break_sound.play()
                                
                if self.block_texture == wood_texture:
                    wood_break_sound.play()
                

                invoke(destroy, self)

def input(key):
    if key == 'escape':
        application.quit()

for z in range(17):
    for x in range(17):
        voxel = Voxel((x, 0, z))

game.run()