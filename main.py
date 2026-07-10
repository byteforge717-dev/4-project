# class Avto:
#     def __init__(self,model,rang,karobka,narx,kilometr=0):
#         self.model=model
#         self.rang=rang
#         self.karobka=karobka
#         self.narx=narx
#         self.kilometr=kilometr
#     def get_info(self):
#         return(f"Model:{self.model}\n"
#            f"Rang:{self.rang}\n"
#            f"Karobka:{self.karobka}\n"
#            f"Narx:{self.narx}\n"
#            f"Kilometr:{self.kilometr}km")
# avto1=Avto("Gentra","Qora","Avtomat",14975,20000)
# print(avto1.get_info())
#3
class Avto:
    def __init__(self,model,rang,karobka,narx,kilometr=0):
        self.model=model
        self.rang=rang
        self.karobka=karobka
        self.narx=narx
        self.kilometr=kilometr
    def get_info(self):
        return (f"Model:{self.model}\n"
                f"Rang:{self.rang}\n"
                f"Karobka:{self.karobka}\n"
                f"Narx:{self.narx}\n"
                f"Kilometr:{self.kilometr}")
    def update_km(self,yangi_km):
        self.kilometr=yangi_km
avto1=Avto("Gentra","Qora","Avtomat",14975,20000)
print(avto1.get_info())
avto1.update_km(12000)
print("Yangilangan keyin: ")
print(avto1.get_info())