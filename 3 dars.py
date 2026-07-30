class Server:
    def __init__(self, nomi, ram, disk):
        self.nomi = nomi
        self.ram = ram
        self.disk = disk

    def texnik_malumot(self):
        print(f"serwer: {self.nomi} | RAM: {self.ram} GB | Disk xajmi: {self.disk} TB")

    def saralash(self, fayl_hajmi):
        disk_gb = self.disk * 1000
        if fayl_hajmi <= disk_gb:
            print(f"{fayl_hajmi} GB fayil {self.disk} TB diskga sigadi bemalol.")
        else:
            print(f"{fayl_hajmi} GB fayl {self.disk} TB diska sigmaydi xecham!")


s = Server("MainServer", 64, 2)
s.texnik_malumot()
s.saralash(1500)