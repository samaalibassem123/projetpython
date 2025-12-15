import json
import requests
class Vehicule:
    def __init__(self, id, marque, modele, annee, prix_jour):
        self.id = id
        self.marque = marque
        self.modele = modele
        self.annee = annee
        self.prix_jour = prix_jour

    def to_dict(self):
        return {
            "id": self.id,
            "marque": self.marque,
            "modele": self.modele,
            "annee": self.annee,
            "prix_jour": self.prix_jour
        }

    def __str__(self):
        return f"Véhicule {self.id} : {self.marque} {self.modele} ({self.annee}) - {self.prix_jour} DT/jour"


class Client:
    def __init__(self, id, nom, prenom, telephone):
        self.id = id
        self.nom = nom
        self.prenom = prenom
        self.telephone = telephone

    def to_dict(self):
        return {
            "id": self.id,
            "nom": self.nom,
            "prenom": self.prenom,
            "telephone": self.telephone
        }

    def __str__(self):
        return f"Client {self.id} : {self.prenom} {self.nom} - Tel: {self.telephone}"


class Location:
    def __init__(self, id, client_id:str, vehicule_id:str, jours:int, montant:float):
        self.id = id
        self.client_id = client_id
        self.vehicule_id = vehicule_id
        self.jours = jours
        self.montant = montant

    def to_dict(self):
        return {
            "id": self.id,
            "client_id": self.client_id,
            "vehicule_id": self.vehicule_id,
            "jours": self.jours,
            "montant": self.montant
        }

    def __str__(self):
        return (
            f"Location {self.id} : {self.client_id}  "
            f"a loué {self.vehicule_id} "
            f"pour {self.jours} jours → {self.montant} DT"
        )




class Main:
    
    Cars = []
    Clients = []
    Locations = []
    
    
    
    
    @staticmethod
    def ShowList(l):
        for el in l:
            print(el)
    
    @staticmethod
    def AddCar():
        try : 
            print("\n=== Ajouter un Véhicule ===")
            while True:
                id = input("ID du véhicule : ")
                if(id in [c['id'] for c in Main.Cars]):
                    print('Id is used before !!')
                    continue
                break
            marque = input("Marque : ")
            modele = input("Modèle : ")
            annee = int(input("Année : "))
            prix_jour = float(input("Prix par jour : "))
            car = Vehicule(id, marque, modele, annee, prix_jour)
            Main.Cars.append(car.to_dict())
            print("---- car added succfully : " , car.__str__())
        except Exception as error:
            print('\n ---- Eroor occurred = ',error)
    
    @staticmethod
    def AddCarFromAPi():
        try : 
            print("\n=== Ajouter un Véhicule ===")
            
            codevin = "1GTG6CEN0L1139305"

            url = "https://car-api2.p.rapidapi.com/api/vin/"+codevin

            headers = {
                    "x-rapidapi-key": "944d5402f1msh54545807418b248p1338f1jsna2169e446879",
                    "x-rapidapi-host": "car-api2.p.rapidapi.com"
                }

            response = requests.get(url, headers=headers)
            data = response.json()
            
          
            print(f'the car with id {codevin} is : ', 'year : ',data['year'], 'model : ',data['model'], "mark : ", data['make'])
            prix = input("set the price the save the car : ")
            
            car = Vehicule(codevin, data['make'], data['model'], data['year'], prix)
            Main.Cars.append(car.to_dict())
            print(car.__str__(), 'Saved Succefully')


        except Exception as error:
            print('\n ---- Eroor occurred = ',error)
    
    
    
    @staticmethod
    def ShowCars():
        print("\n ==== Cars =====")
        if(len(Main.Cars)==0):
            print("There no cars for now")
        else:
            Main.ShowList(Main.Cars)
    
    
    @staticmethod
    def DeleteCar():
        try:
            print("\n=== Delete a Car ===")
            id = input('Give the car ID to delete it : ')
            Main.Cars = [c for c in Main.Cars  if c['id'] != id]
            print(f"Car with id = {id} was deleted succefully")
        except Exception as e:
            print("An Error accured : ", e)
    
    
    @staticmethod
    def AddClient():
        try:
            print("\n=== Ajouter un Client ===")

            while True:
                id = input("ID du client : ")
                if(id in [c['id'] for c in Main.Clients]):
                    print('Id is used before !!')
                    continue
                break
            nom = input("Nom : ")
            prenom = input("Prénom : ")
            while True:
                telephone = input("Téléphone : ")
                if(len(telephone) < 8):
                    print('tel should have 8 numbers')
                    continue
                break
            client = Client(id, nom, prenom, telephone)
            Main.Clients.append(client.to_dict())
            print("\nClient ajouté avec succès !")
            Main.ShowList(Main.Clients)
        except Exception as error:
            print('\n---- Error occurred =', error)
        

    
    
    @staticmethod
    def Louer():
        
        while True :
            print("\n ==== Rent a car ===")
            print("\n to go back type ' * '")
            cl_id = input('enter your client_id : ')
            if(cl_id=="*"):
                break
            if(cl_id not in [c["id"] for c in Main.Clients]):
                print("there is no  client with this id")
                continue
            
            # check for available cars for renting
            available_cars = [c for c in Main.Cars if c['id'] not in [rc['vehicule_id'] for rc in Main.Locations] ]
            print('\n === Available Cars for renting ===')
            Main.ShowList(available_cars)

            while True:
                c_id = input("choose your  the car id : ")
                if(c_id not in [ac["id"] for ac in available_cars]):
                    print('chosse a coorect Car Id from the available ones')
                    continue
                break
        
            
            
            # Get the client
            client = [c for c in Main.Clients if c['id'] == cl_id][0]
            print("the client : ", client)
            
            # Get the rented car
            rcar = [c for c in available_cars if c['id'] == c_id][0]
            print("the rented Car :", rcar)
            

            while True:
                j = int(input('how much day do u want to rented = '))
                if not isinstance(j, int):
                    print("enter a number")
                    continue
                break

            
            lc = Location(len(Main.Locations), cl_id, c_id, j, j * rcar['prix_jour'] )
            Main.Locations.append(lc.to_dict())
            print(lc.__str__())
            print(Main.Locations)
                
            break
        
    
    @staticmethod
    def ShowRentedCars():
        print('\n === Location ===')
        if(Main.Locations == 0):
            print('Empty')
        else:
            Main.ShowList(Main.Locations)
    
    @staticmethod
    def Save():
        try : 
            with open('cars.json', 'w') as f:
                json.dump(Main.Cars, f, indent="\t")
            
            with open('clients.json', 'w') as f:
                json.dump(Main.Clients, f, indent="\t")
                
            with open('locations.json', 'w') as f:
                json.dump(Main.Locations, f, indent="\t")
            print("Saved all succesfulyy")
        except Exception as e:
            print(e)
        
        
    
    @staticmethod
    def Charger():
        with open('cars.json', 'r') as f:
            cars = json.load(f)
        print('\n === cars.json ===')
        Main.ShowList(cars)
        
        with open('clients.json', 'r') as f:
            clients = json.load(f)
        print('\n === clients.json ===')
        Main.ShowList(clients)      
            
        with open('locations.json', 'r') as f:
            locations = json.load(f) 
        print('\n === locations.json ===')
        Main.ShowList(locations) 
            