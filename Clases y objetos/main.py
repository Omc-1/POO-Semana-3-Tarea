from leon import Leon
from colibri import Colibri
from Ballena_azul import Ballena_azul

if __name__ == "__main__":

    print("-- Creando animales --")

    my_cat = Leon(race="Leon", type="africano", num_patas=4)
    my_bird = Colibri(race="Colibri", type="volador", max_altitude=45.7)
    my_whale = Ballena_azul(race="ballena azul", type="acuatico", is_runner=False)

    print("\n-- Demostrando polimorfismo --")

    animal_kingdom = [my_cat, my_bird, my_whale]

    for animal in animal_kingdom:
        animal.move()