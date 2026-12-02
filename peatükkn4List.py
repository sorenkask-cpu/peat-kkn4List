from random import *
ostud=["piim", "sai", "leib", "õunad", "juust"]
hinnad=[]
for i in range(len(ostud)):
    hind=round(uniform(0.5, 3), 2)
    hinnad.append(hind)
print("Tere tulemast ostunimekirja programmi!")
print("Meil on: ", ostud)
print("Hinnad on: ", hinnad)
for i in range(len(ostud)):
    print(f"kui palju {ost} soovid osta? ")


 vastus=input(f"Kui palju {ost} soovid osta? ")

 if vastus.lower()=="jah":
     while True:
         kogus=input(f"Kui palju {ost} soovid osta? ")
         if kogus.isdigit():
             kogus=int(kogus)
             summa=kogus*hinnad[ostud.index(ost)]
             ostukorv.append((ost, kogus, hinnad[ostud.index(ost)], summa))
             break
         else:
             print("Vale sisend! Palun siseta täisarv.")
 elif vastus.lower()=="ei":
     continue
 else:
       print("Vale sisend! Palun siseta täisarv.")
      continue
             



 kokku=0
 for ost in ostukorv:
     kokku+=ost[3]
     print("Tšekk:")
 for ost in ostukorv:
print(f"Kokku: {kokku} €")
#Lisa lõppu kott, algusesse munad, eemalda leib. sorteeri tähestiku järgi ja väljasta iga toode eraldi real numbriga.
ostud.append("kott")
ostud.insert(0, "munad")
ostud.remove("leib")
ostud.sort()
for i, toode in enumerate(ostud, 1): #


# 3. Nädalapäev

nädalapäevad=["Esmaspäev", "Teisipäev", "Kolmapäev", "Neljapäev", "Reede", "laupäev", "Pühapäev"]
while True:
    päev = input(siseta nädalapäeva number (1-7), ")
    if päev.isdigit():
         päev = int(päev)
         if 1 <= päev <= 7:
              print("Nädalapäev:", Nädalapäevad[päev - 1])
              break
          else:
              print("Vale number! Palun siseta number vahemikkus 1-7.")
    else:
        print("Vale sisend! Palun siseta number.")


