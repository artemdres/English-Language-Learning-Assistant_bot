import telebot
import json
import random


tokin="7856864753:AAFuycrOPayMlnXqeLYUf8cP82VaRyWGWBg"
bot=telebot.TeleBot(tokin)
fail=open("slovar.json", "r", encoding="UTF-8")
slovar=json.load(fail)
fail.close()



def none_komand(message):
    return True








@bot.message_handler(["start"])
def obrabocik_start(message):
    bot.send_message(message.chat.id, "привет")


@bot.message_handler(["dobavit_slovo"])
def obrabocik_dobavit_slovo(message):
    rezultat_deleni_po_probely=message.text.split(" ")
    elementi_colicestava=len(rezultat_deleni_po_probely)
    if elementi_colicestava==3:
        rus=rezultat_deleni_po_probely[1]
        eng=rezultat_deleni_po_probely[2]
        if str(message.chat.id) in slovar:
            znaceni_ID=slovar[str(message.chat.id)]
            znaceni_ID[rus]=eng
        else:
            slovar[str(message.chat.id)]={rus: eng}
        fail=open("slovar.json", "w", encoding="UTF-8")
        json.dump(slovar, fail,ensure_ascii=False, indent=4 )
        fail.close()
        bot.send_message(message.chat.id, "вы успешно добавили слова в свой список")
    else: 
        bot.send_message(message.chat.id, "вы должны написать русское и англиское слово , после команды /dobavit_slovo ")
        




@bot.message_handler(["show_words"])
def obrabocik_show_words(message):
    
    if str(message.chat.id) in slovar:
        slovar_polzetela=slovar[str(message.chat.id)]
        for rus_slovo in slovar_polzetela:
            eng_slovo=slovar_polzetela[rus_slovo]
            bot.send_message(message.chat.id, rus_slovo+" "+eng_slovo)

    else:
        bot.send_message(message.chat.id, "у вас нет слов")

@bot.message_handler(["help"])
def obrabocik_help(message):
    bot.send_message(message.chat.id, "/show_word-перевод русcкого слова в вашем словаре\n /show_words- все ваши слова \n /dobavit_slovo- добавить слово \n /viktarina- игра ")


@bot.message_handler(["show_word"])
def obrabocik_show_word(message):
    rezultat_deleni_po_probely=message.text.split(" ")
    elementi_colicestava=len(rezultat_deleni_po_probely)
    if elementi_colicestava==2:
        rus=rezultat_deleni_po_probely[1]
        if str(message.chat.id) in slovar:
            slovar_polzovatela=slovar[str(message.chat.id)]
            if rus in slovar_polzovatela:
                eng_slovo=slovar_polzovatela[rus]
                bot.send_message(message.chat.id, "перевод слова="+eng_slovo)
            
            else:
                bot.send_message(message.chat.id, "нет перевода")
        else:
            bot.send_message(message.chat.id, "у вас нет словаря")
    else: 
        bot.send_message(message.chat.id, "вы должны написать русское слово, после команды /show_word ")

def rus_slova(id):
    rus=[]
    slovar_polzovatela=slovar[str(id)]
    for rus_slova in slovar_polzovatela:
        rus.append(rus_slova)
    return rus



def perevod(message, eng_slova, pravelnie, ne_pravelne ):
    
    
    
    if message.text!="stop":
        if message.text==eng_slova:
            bot.send_message(message.chat.id, "правильно")
            pravelnie=pravelnie+1
        else: 
            bot.send_message(message.chat.id, "не правильно. \n правельный ответ="+eng_slova)
            ne_pravelne=ne_pravelne+1
        rus_slova_polzovatela=rus_slova(message.chat.id)
        coliceslo_slov_rus=len(rus_slova_polzovatela)
        slycanoe_rus_slovo=rus_slova_polzovatela[random.randint(0, coliceslo_slov_rus-1)]
        slovar_polzovatela=slovar[str(message.chat.id)]
        eng_slova=slovar_polzovatela[slycanoe_rus_slovo]
        bot.send_message(message.chat.id, "переведите это слово= "+slycanoe_rus_slovo)
        bot.register_next_step_handler_by_chat_id(message.chat.id, perevod, eng_slova, pravelnie, ne_pravelne)
    else:
        bot.send_message(message.chat.id, "викторина окончена.\n правельных ответов="+str(pravelnie)+"\n не правельных ответов="+str(ne_pravelne))
    return perevod



@bot.message_handler(["viktarina"])
def obrabocik_viktarina(message):
    pravelnie=0
    ne_pravelne=0
    rus_slova_polzovatela=rus_slova(message.chat.id)
    coliceslo_slov_rus=len(rus_slova_polzovatela)
    slycanoe_rus_slovo=rus_slova_polzovatela[random.randint(0, coliceslo_slov_rus-1)]
    slovar_polzovatela=slovar[str(message.chat.id)]
    eng_slova=slovar_polzovatela[slycanoe_rus_slovo]
    bot.send_message(message.chat.id, "переведите это слово= "+slycanoe_rus_slovo)
    bot.register_next_step_handler_by_chat_id(message.chat.id, perevod, eng_slova, pravelnie, ne_pravelne )
    



def privetctvie_bota(message):
    ima=message.text
    bot.send_message( message.chat.id, "здраствуй "+str(ima))
    


@bot.message_handler(["hello"])
def obrabocik_hello(message):
    
    
    bot.send_message(message.chat.id, "как вас завут?")
    
   
    bot.register_next_step_handler_by_chat_id(message.chat.id, privetctvie_bota  )



@bot.message_handler(func=none_komand)
def obrabocik_none_komande(message):
    
    
    if message.text.lower()=="привет":
        bot.send_message(message.chat.id, "привет, челоек")
    elif message.text.lower()=="как дела?":
        bot.send_message(message.chat.id, "хорош, а у тебя?")
    else:
        bot.send_message(message.chat.id, "команду не знаю, ничем не помогу")
    



bot.polling()