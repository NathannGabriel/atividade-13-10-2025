import csv
import os

INPUT_DEFAULT = 'filmes_avaliacao.csv'
OUTPUT_DEFAULT = 'filmes_indicacao.csv'
TOP_N = 5


def ler_avaliacoes(path):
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


def salvar_indicacoes(filmes, path):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['year', 'title', 'rating'])
        for m in filmes:
            writer.writerow([m['year'], m['title'], m['rating']])


def main():
    cwd = os.getcwd()
    input_path = os.path.join(cwd, INPUT_DEFAULT)
    output_path = os.path.join(cwd, OUTPUT_DEFAULT)

    if not os.path.exists(input_path):
        print(f"Arquivo de avaliações não encontrado: {input_path}")
        return

    filmes = ler_avaliacoes(input_path)
    # ordenar por nota desc, empate por título (alfabético)
    filmes_sorted = sorted(filmes, key=lambda m: (-m['rating'], m['title'].lower()))
    top = filmes_sorted[:TOP_N]
    salvar_indicacoes(top, output_path)
    print(f"Top {len(top)} filmes salvos em: {output_path}")


if __name__ == '__main__':
    main()
