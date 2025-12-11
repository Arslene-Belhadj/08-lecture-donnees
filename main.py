"CODE FICHIER"
#### Imports et définition des variables globales

FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    with open(filename, 'r', encoding='utf8') as file:
        data = []
        for line in file:
            numbers = line.strip().split(';')
            data.append([int(num) for num in numbers])
    return data

def get_list_k(data, k):
    "liste"
    return data[k]

def get_first(data):
    "premier"
    return data[0]

def get_last(data):
    "dernier"
    return data[-1]

def get_max(data):
    "max"
    return max(data)

def get_min(data):
    "min"
    return min(data)

def get_sum(data):
    "somme"
    return sum(data)


#### Fonction principale


def main():
    "fonction main"
    data = read_data(FILENAME)
    for i, l in enumerate(data):
        print(i, l)
    k = 37
    print(k, get_list_k(data, 37))


if __name__ == "__main__":
    main()
