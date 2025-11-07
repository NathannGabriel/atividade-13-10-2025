import csv
import os

INPUT_DEFAULT = 'filmes_indicacao.csv'


def ler_indicacoes(path):
    filmes = []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                rating = float(row.get('rating', '0'))
            except ValueError:
                rating = 0.0
            filmes.append({'year': row.get('year', '').strip(), 'title': row.get('title', '').strip(), 'rating': rating})
    return filmes


def main():
    cwd = os.getcwd()
    input_path = os.path.join(cwd, INPUT_DEFAULT)

    if not os.path.exists(input_path):
        print(f"Arquivo de indicação não encontrado: {input_path}")
        return

    filmes = ler_indicacoes(input_path)
    # já esperávamos que estejam ordenados, mas garantir ordenação por nota desc
    filmes_sorted = sorted(filmes, key=lambda m: -m['rating'])

    print('Top filmes (do maior para o menor):')
    for m in filmes_sorted:
        print(f"{m['title']} ({m['year']}) - Nota: {m['rating']}")


if __name__ == '__main__':
    main()
