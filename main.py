import os

def katalogni_ochirish(katalog_nomi):
    try:
        os.rmdir(katalog_nomi)
        print(f"{katalog_nomi} katalogi o'chirildi.")
    except FileNotFoundError:
        print(f"{katalog_nomi} katalogi topilmadi.")
    except OSError:
        print(f"{katalog_nomi} katalogi o'chirishda xatolik yuz berdi.")

def faylni_ochirish(fayl_nomi):
    try:
        os.remove(fayl_nomi)
        print(f"{fayl_nomi} fayli o'chirildi.")
    except FileNotFoundError:
        print(f"{fayl_nomi} fayli topilmadi.")
    except OSError:
        print(f"{fayl_nomi} fayli o'chirishda xatolik yuz berdi.")

def modulni_ochirish(modul_nomi):
    try:
        import importlib
        importlib.util.find_spec(modul_nomi)
        importlib.util.find_spec(modul_nomi).loader.exec_module(modul_nomi)
        del modul_nomi
        print(f"{modul_nomi} moduli o'chirildi.")
    except ModuleNotFoundError:
        print(f"{modul_nomi} moduli topilmadi.")
    except AttributeError:
        print(f"{modul_nomi} moduli o'chirishda xatolik yuz berdi.")

def main():
    katalog_nomi = input("Katalog nomini kiriting: ")
    fayl_nomi = input("Fayl nomini kiriting: ")
    modul_nomi = input("Modul nomini kiriting: ")

    katalogni_ochirish(katalog_nomi)
    faylni_ochirish(fayl_nomi)
    modulni_ochirish(modul_nomi)

if __name__ == "__main__":
    main()
