
class Device:
    def __init__(self, brand, model):
        self.brand = brand          
        self._battery = 100          

    def charge(self, amount):
        """Recharge the device battery."""
        self._battery = min(100, self._battery + amount)
        print(f"{self.brand} charged. Battery at {self._battery}%.")

    def use(self, amount):
        """Use the device, draining battery."""
        if self._battery - amount >= 0:
            self._battery -= amount
            print(f"{self.brand} used. Battery at {self._battery}%.")
        else:
            print("Battery too low. Please recharge!")

# Child class (Inheritance)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)  # call parent constructor
        self.model = model
        self.os = os
        self.storage = storage
        self.apps = []  

    def get_battery_status(self):
        return f"Battery level: {self._battery}%"

    
    def use(self, amount):
        if self._battery - amount >= 0:
            self._battery -= amount
            print(f"Smartphone {self.model} running {self.os}. Battery now {self._battery}%.")
        else:
            print(f"{self.model} is shutting down... Battery empty!")


    def install_app(self, app_name):
        self.apps.append(app_name)
        print(f"Installed {app_name} on {self.model}.")

    def list_apps(self):
        if self.apps:
            print(f"Apps on {self.model}: {', '.join(self.apps)}")
        else:
            print(f"No apps installed on {self.model}.")


phone1 = Smartphone("Samsung", "Galaxy S23", "Android", "256GB")
phone2 = Smartphone("Apple", "iPhone 14", "iOS", "128GB")

phone1.install_app("WhatsApp")
phone1.install_app("YouTube")
phone1.list_apps()

phone1.use(30)
print(phone1.get_battery_status())

phone2.use(50)
phone2.charge(20)
print(phone2.get_battery_status())
