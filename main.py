from models import Main

MENU  = """
1 Ajouter véhicule

2 Ajouter véhicule via API

3 Afficher véhicules

4 Supprimer véhicule

5 Ajouter client

6 Louer un véhicule

7 Afficher toutes les locations

8 Sauvegarder

9 Charger

0 Quitter
"""

Run = True

while Run :
    print(MENU)
    anw = input("Enter an option: ")
    
    try:
        choice = int(anw)
        if choice == 1:
            Main.AddCar()
        elif choice == 2:
            Main.AddCarFromAPi()
        elif choice == 3:
            Main.ShowCars()
        elif choice == 4:
            Main.DeleteCar()
        elif choice == 5:
            Main.AddClient()
        elif choice == 6:
            Main.Louer()
        elif choice == 7:
            Main.ShowRentedCars()
        elif choice == 8:
            Main.Save()
        elif choice == 9:
            Main.Charger()
        elif choice == 0:
            Run = False
        else:
            print("---- Invalid choice, please enter a number between 0 and 9.")
    except Exception as e:
            print("---- An error occurred:", e)


                