import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# URL inicial do site
base_url = "https://www.delgo.com.br/"

# Conjunto para armazenar URLs já visitadas para evitar repetições
visited_urls = set()
# Lista para armazenar as URLs a serem salvas
found_urls = []

def save_urls_to_file(filename="urls.txt"):
    """
    Salva a lista de URLs em um arquivo, uma por linha.
    """
    with open(filename, 'w', encoding='utf-8') as file:
        for url in found_urls:
            file.write(url + '\n')
    print(f"\nLista de URLs salva em '{filename}'")

def scrape_urls(url):
    """
    Função recursiva para rastrear o site e coletar URLs.
    """
    # Se a URL já foi visitada ou não pertence ao domínio, pare
    if url in visited_urls or not url.startswith(base_url):
        return

    print(f"Rastreando: {url}")
    visited_urls.add(url)
    found_urls.append(url)

    try:
        # Faz a requisição para a página
        response = requests.get(url, timeout=10)

        # Se a requisição foi bem-sucedida (código 200)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')

            # Encontra todos os links <a> na página
            for link in soup.find_all('a', href=True):
                href = link['href']
                
                # Converte o link relativo em absoluto
                full_url = urljoin(base_url, href)

                # Rastreia o próximo link se ele ainda não foi visitado
                if full_url not in visited_urls and full_url.startswith(base_url):
                    scrape_urls(full_url)

    except requests.exceptions.RequestException as e:
        # Pula a URL se houver um erro de conexão
        pass

# Inicia o processo de rastreamento
scrape_urls(base_url)

# Salva todas as URLs encontradas em um arquivo
save_urls_to_file()