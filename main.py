import json

def oq_json(fayl_nomi):
    try:
        with open(fayl_nomi, 'r') as f:
            json_fayl = json.load(f)
            return json_fayl
    except FileNotFoundError:
        print("Fayl topilmadi.")
        return None
    except json.JSONDecodeError:
        print("Faylda JSON formati topilmadi.")
        return None

# Faylni o'qish uchun misol
fayl_nomi = 'json_fayl.json'
json_fayl = oq_json(fayl_nomi)
print(json_fayl)
