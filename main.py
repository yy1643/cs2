import sys
import os

# We put everything in a function so it can be safely imported during tests
def create_app():
    from ursina import Ursina, Entity, Sky, color
    from ursina.prefabs.first_person_controller import FirstPersonController

    app = Ursina()

    # Setup Ground
    ground = Entity(
        model='plane',
        scale=(100, 1, 100),
        color=color.lime.tint(-.2),
        texture='white_cube',
        texture_scale=(100,100),
        collider='box'
    )

    # Setup Sky
    sky = Sky()

    # Setup Player
    player = FirstPersonController(y=2, origin_y=-.5)

    # Setup Gun
    gun = Entity(
        model='cube',
        parent=app.camera.ui,
        scale=(0.1, 0.1, 0.4),
        color=color.black,
        position=(0.4, -0.4, 0.5),
        rotation=(-10, -10, 0)
    )

    # Setup Obstacles
    import random
    obstacles = []
    for i in range(20):
        obstacle = Entity(
            model='cube',
            color=color.orange,
            scale=(random.uniform(1, 3), random.uniform(1, 4), random.uniform(1, 3)),
            position=(random.uniform(-40, 40), 0, random.uniform(-40, 40)),
            collider='box'
        )
        obstacle.y = obstacle.scale_y / 2
        obstacles.append(obstacle)

    # To handle inputs in Ursina correctly when wrapped in a class/function
    # We create an invisible entity to handle global events
    event_handler = Entity()

    def input(key):
        if key == 'left mouse down':
            from ursina import raycast, invoke
            # Animate gun recoil
            gun.position = (0.4, -0.3, 0.4)
            invoke(setattr, gun, 'position', (0.4, -0.4, 0.5), delay=0.1)

            # Raycast for shooting
            hit_info = raycast(player.camera_pivot.world_position, player.camera_pivot.forward, distance=100)
            if hit_info.hit:
                if hit_info.entity in obstacles:
                    # Flash red on hit
                    hit_info.entity.color = color.red
                    invoke(setattr, hit_info.entity, 'color', color.orange, delay=0.1)

    event_handler.input = input

    return app, ground, sky, player, gun, obstacles, event_handler

if __name__ == '__main__':
    # Only import Ursina when running main.py directly,
    # to avoid starting the window when testing
    app, ground, sky, player, gun, obstacles, event_handler = create_app()
    app.run()
