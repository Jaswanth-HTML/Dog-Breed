class DogBreed:
    def __init__(self, name, origin, size, lifespan):
        self.name = name
        self.origin = origin
        self.size = size
        self.lifespan = lifespan

    def display_info(self):
        print("\nBreed Name :", self.name)
        print("Origin     :", self.origin)
        print("Size       :", self.size)
        print("Lifespan   :", self.lifespan)


class DogBreedApp:
    def __init__(self):
        self.breeds = []

    def add_breed(self):
        name = input("Enter Breed Name: ")
        origin = input("Enter Origin: ")
        size = input("Enter Size (Small/Medium/Large): ")
        lifespan = input("Enter Lifespan (e.g., 10-15 years): ")

        breed = DogBreed(name, origin, size, lifespan)
        self.breeds.append(breed)
        print("\nBreed added successfully!")

    def view_breeds(self):
        if len(self.breeds) == 0:
            print("\nNo breeds available.")
        else:
            print("\n--- Dog Breeds List ---")
            for breed in self.breeds:
                breed.display_info()

    def search_breed(self):
        search_name = input("Enter breed name to search: ")
        found = False

        for breed in self.breeds:
            if breed.name.lower() == search_name.lower():
                breed.display_info()
                found = True
                break

        if not found:
            print("\nBreed not found.")

    def run(self):
        while True:
            print("\n====== Dog Breed App ======")
            print("1. Add Breed")
            print("2. View All Breeds")
            print("3. Search Breed")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_breed()
            elif choice == "2":
                self.view_breeds()
            elif choice == "3":
                self.search_breed()
            elif choice == "4":
                print("Exiting App. Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")


# Run the App
app = DogBreedApp()
app.run()
