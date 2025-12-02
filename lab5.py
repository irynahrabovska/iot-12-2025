class Furniture:
    def __init__(self, name, coordinates):
        self.name = name
        self.coordinates = coordinates 
        print(f"[+] Створено об'єкт: {self.name} з координатами {self.coordinates}")

    def __del__(self):
        print(f"[-] Об'єкт {self.name} видалено")

    def get_name(self):
        return self.name

    def get_coordinates(self):
        return self.coordinates

    def set_coordinates(self, new_coords):
        self.coordinates = new_coords

    def display_info(self):
        print(f"{self.name}: координати {self.coordinates}")


class Bed(Furniture):
    def __init__(self, coordinates, size="Queen"):
        super().__init__("Ліжко", coordinates)
        self.size = size

    def display_info(self):
        print(f"{self.name} ({self.size}) знаходиться за координатами {self.coordinates}")


class Table(Furniture):
    def __init__(self, coordinates, shape="Круглий"):
        super().__init__("Стіл", coordinates)
        self.shape = shape

    def display_info(self):
        print(f"{self.name} ({self.shape}) знаходиться за координатами {self.coordinates}")


class Carpet(Furniture):
    def __init__(self, coordinates, color="Сірий"):
        super().__init__("Килим", coordinates)
        self.color = color

    def display_info(self):
        print(f"{self.name} ({self.color}) знаходиться за координатами {self.coordinates}")

class Room:
    def __init__(self, name):
        self.name = name
        self.objects = []
        print(f"[+] Кімната '{self.name}' створена")

    def __del__(self):
        print(f"[-] Кімната '{self.name}' видалена")

    def add_object(self, obj):
        for existing in self.objects:
            same_x = existing.get_coordinates()[0] == obj.get_coordinates()[0]
            same_y = existing.get_coordinates()[1] == obj.get_coordinates()[1]
            same_xy = existing.get_coordinates() == obj.get_coordinates()

            if same_xy:
                print(f"[X] Неможливо додати {obj.get_name()} — координати {obj.get_coordinates()} вже зайняті ({existing.get_name()})")
                return
            elif same_x:
                print(f"[!] Увага: по осі X ({obj.get_coordinates()[0]}) вже стоїть {existing.get_name()}")
            elif same_y:
                print(f"[!] Увага: по осі Y ({obj.get_coordinates()[1]}) вже стоїть {existing.get_name()}")

        self.objects.append(obj)
        print(f"[+] Додано {obj.get_name()} до кімнати '{self.name}'")

    def remove_object(self, name):
        for obj in self.objects:
            if obj.get_name() == name:
                self.objects.remove(obj)
                print(f"[-] Видалено {name} з кімнати '{self.name}'")
                return
        print(f"[!] Об'єкт {name} не знайдено у кімнаті")

    def rearrangement(self, name, new_coords):
        for obj in self.objects:
            if obj.get_name() == name:
                for existing in self.objects:
                    if existing != obj:
                        same_x = existing.get_coordinates()[0] == new_coords[0]
                        same_y = existing.get_coordinates()[1] == new_coords[1]
                        same_xy = existing.get_coordinates() == new_coords

                        if same_xy:
                            print(f"[X] Неможливо переставити {name} — місце {new_coords} вже зайняте ({existing.get_name()})")
                            return
                        elif same_x:
                            print(f"[!]  по осі X ({new_coords[0]}) вже стоїть {existing.get_name()}")
                        elif same_y:
                            print(f"[!]  по осі Y ({new_coords[1]}) вже стоїть {existing.get_name()}")

                old_coords = obj.get_coordinates()
                obj.set_coordinates(new_coords)
                print(f"[↔] Переставлено {name}: {old_coords} -> {new_coords}")
                return
        print(f"[!] Об'єкт {name} не знайдено")

    def show_objects(self):
        print(f"\nВміст кімнати '{self.name}':")
        if not self.objects:
            print("Кімната порожня.")
        else:
            for obj in self.objects:
                obj.display_info()

def main():
    my_room = Room("Кімната мрії")

    bed = Bed([2, 3], "King")
    table = Table([1, 1], "Прямокутний")
    carpet = Carpet([0, 0], "Синій")

    my_room.add_object(bed)
    my_room.add_object(table)
    my_room.add_object(carpet)

    my_room.show_objects()

    my_room.rearrangement("Стіл", [3, 4])
    my_room.rearrangement("Килим", [2, 2])

    my_room.show_objects()

    my_room.remove_object("Ліжко")

    my_room.show_objects()

if __name__ == "__main__":
    main()

