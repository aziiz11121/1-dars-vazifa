class Bugtracker:
    def __init__(self, loyiha_nomi, xatolar, dasturchi):
        self.loyiha_nomi = loyiha_nomi
        self.xatolar = xatolar if xatolar is not None else []
        self.dasturchi = dasturchi

    def xato_qoshish(self, xato):
        self.xatolar.append(xato)

    def hisobot(self):
        print(f"Layixa: {self.loyiha_nomi} | Kodchisi: {self.dasturchi}")
        print("Xatoliklar royxati:")
        if not self.xatolar:
            print("  Hozircha xatolar yoq ekan.")
        else:
            for i, xato in enumerate(self.xatolar, 1):
                print(f"  {i}. {xato}")


b = Bugtracker("OnlineShop", [], "Vali")
b.xato_qoshish("Login saxifasi ishlamayapti")
b.xato_qoshish("Toluvda oshibka beryapti")
b.hisobot()