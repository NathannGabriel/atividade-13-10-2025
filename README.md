# atividade-13-10-2025

Arquivos incluídos:
- `filmes.csv` e `filmes.txt` — lista de filmes (ano, título).
- `avaliacao.py` — lê `filmes.csv`, solicita nota (0-10) para cada filme e salva em `filmes_avaliacao.csv`.
- `indicacao.py` — lê `filmes_avaliacao.csv`, seleciona os 5 filmes com maiores notas (empate por título alfabético) e salva em `filmes_indicacao.csv`.
- `top_filmes.py` — lê `filmes_indicacao.csv` e imprime na tela os filmes do maior para o menor.

Como usar (PowerShell):

1) Entrar na pasta do projeto:

```powershell
Set-Location -Path "C:\Users\natha\OneDrive\Área de Trabalho\atividade-13-10-2025"
```

2) Rodar avaliação (isso vai pedir notas no terminal):

```powershell
python .\avaliacao.py
```

3) Gerar indicações (top 5):

```powershell
python .\indicacao.py
```

4) Mostrar o top filmes:

```powershell
python .\top_filmes.py
```

Git (criar repositório remoto no GitHub):

Eu não tenho credenciais para criar o repositório remoto na sua conta.
Você pode criar o repositório `atividade-13-10-2025` pelo site do GitHub ou usando a CLI `gh` e então fazer push com os comandos abaixo.

Comandos sugeridos (PowerShell):

```powershell
Set-Location -Path "C:\Users\natha\OneDrive\Área de Trabalho\atividade-13-10-2025"
git init
git add .
git commit -m "Adiciona arquivos da atividade 13-10-2025"
# criar repositório remoto via gh (opcional):
# gh repo create seu-usuario/atividade-13-10-2025 --public --source=. --remote=origin --push
# ou adicionar remoto manualmente (substitua <URL> pelo repositório que você criou no GitHub):
# git remote add origin <URL>
# git branch -M main
# git push -u origin main
```

Se quiser, eu posso inicializar o git localmente e fazer o primeiro commit para você. Para criar o repositório remoto, preciso que você me autorize a usar suas credenciais (por exemplo, via `gh auth login`) ou você pode criar o repo e eu ajudo com o push.
