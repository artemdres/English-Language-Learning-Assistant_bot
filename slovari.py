import json








# slovar={"миша":"123", "артур":"231", "рома":"321"}
# print(slovar)
# artye=slovar["артур"]
# print(artye)
# slovar["маша"]="9635"
# print(slovar)





# q=0
# magazin={}

# while q<1:
#     tovar=input("товар ")
#     cena=input("цена ")
#     if tovar!="":
#         magazin[tovar]=cena
#     else:
#         print(magazin)
#         q=1







# slovar={"2131242353":{"кот" : "ket", "собака":"dog"}, "426463257":{"дом": "home",}}

# fail=open("slova.json", "w", encoding="UTF-8"  )
# json.dump(slovar,fail , ensure_ascii=False, indent=4)
# fail.close()


fail=open("slova.json", "r", encoding="UTF-8")
slovar=json.load(fail)
fail.close
print(slovar)














# id=slovar["426463257"]
# id["свинка"]="pig"
# slovar["31322525"]={"дом": "home"}
# print(slovar)
# if "2131242353" in slovar:
#     print("есть")
# else:
#     print("нету")



# def vozrat(text):
#     rezultat_deleni_po_probely=text.split(" ")
#     one_slovo=rezultat_deleni_po_probely[0]
#     dva_slovo=rezultat_deleni_po_probely[-1]
#     spisok=[one_slovo, dva_slovo]
#     return spisok

    
# p=vozrat("мама ушла в магазин")
# print(p)

