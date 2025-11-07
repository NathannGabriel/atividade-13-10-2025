import csv
import os

INPUT_DEFAULT = 'filmes.csv'
OUTPUT_DEFAULT = 'filmes_avaliacao.csv'


def ler_filmes(input_path):
    filmes = []
    if input_path.lower().endswith('.csv'):
        with open(input_path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # espera colunas: year, title
                filmes.append({'year': row.get('year', '').strip(), 'title': row.get('title', '').strip()})
    else:
        # formato simples: cada linha 'YYYY, Title'
        with open(input_path, encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = [p.strip() for p in line.split(',', 1)]
                if len(parts) == 2:
                    year, title = parts
                else:
                    year, title = '', parts[0]
                filmes.append({'year': year, 'title': title})
    return filmes


def pedir_nota_para(titulo, ano):
    prompt = f"Digite a nota para '{titulo}' ({ano}) entre 0 e 10: "
    while True:
        try:
            val = input(prompt).strip()
            # aceitar vírgula como separador decimal
            val = val.replace(',', '.')
            nota = float(val)
            if 0 <= nota <= 10:
                # arredondar para uma casa decimal por consistência
                return round(nota, 1)
            else:
                print('Valor inválido: a nota deve estar entre 0 e 10. Tente novamente.')
        except ValueError:
            print('Entrada inválida: digite um número entre 0 e 10.')


def salvar_avaliacoes(filmes, output_path):
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['year', 'title', 'rating'])
        for m in filmes:
            writer.writerow([m['year'], m['title'], m['rating']])


def main():
    cwd = os.getcwd()
    input_path = os.path.join(cwd, INPUT_DEFAULT)
    output_path = os.path.join(cwd, OUTPUT_DEFAULT)

    if not os.path.exists(input_path):
        print(f"Arquivo de filmes não encontrado: {input_path}")
        return

    filmes = ler_filmes(input_path)
    respostas = []
    print('Informe uma nota de 0 a 10 para cada filme.')
    for m in filmes:
        nota = pedir_nota_para(m['title'], m['year'])
        respostas.append({'year': m['year'], 'title': m['title'], 'rating': nota})

    salvar_avaliacoes(respostas, output_path)
    print(f"Avaliações salvas em: {output_path}")


if __name__ == '__main__':
    main()
