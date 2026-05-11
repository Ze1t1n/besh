phonenumbers = {
    "Мама": 791412236565, "Влад": 79145357698, "Вовчик": 74362531258,
    "Глеб": 79996766767, "Марина": 77462536510, "Катюха": 79245738274,
    "Костя": 79143566238, "Вадим": 79998763464, "Вероничка": 7963454631}
while True:
    try:
        print(" Команды: ")
        x = " Добавть контакт, Удалить контакт, Изменить контакт, Найти номер контакта, Выход"
        kir = x.split(", ")
        for i in range(len(kir)):
            kir[i] = kir[i].capitalize()
        result = ", ".join(kir)
        print(result)
        gig = input(" Мне надо: ")
        gig = gig.capitalize()
        if gig == "Добавить контакт":
            print(" какой контакт хотите добавить ")
            name = input("Имя: ")
            name = name.capitalize()
            number = input("Номер телефона: ")
            phonenumbers[name] = number
            print(phonenumbers)
            print("Контакт", name, "успешно добавлен")
        elif gig == "Удалить контакт":
            print(" Какой контакт хотите удалить ")
            print(phonenumbers.keys())
            name = input(" Имя: ")
            name = name.capitalize()
            if name in phonenumbers:
                phonenumbers.pop(name)
                print(" Контакт", name, "успешно удалел")
            else:
                print(" Такого контакта нету")
        elif gig == "Изменить контакт":
            print(" Какой контакт хотите изменить")
            print(phonenumbers.keys())
            name = input(" Имя: ")
            name = name.capitalize()
            if name in phonenumbers:
                number = input(" Новый номер телефона: ")
                phonenumbers[name] = number
                print(phonenumbers)
                print(" Контакт", name, "успешно изменен")
            else:
                print(" Такого контакта не существует")
        elif gig == "Найти номер контакта":
            print(" Выберете имя ", phonenumbers.keys())
            name = input(" Имя: ")
            if name in phonenumbers:
                print(" Номер контакта", name, phonenumbers[name])
            else:
                print(" Такого контакта не сущствует")
        elif gig == "Выход":
            print(" Досвидания")
            break
        else:
            print(" Не известная команда")
    except:
        print(" Произошла ошибка")

