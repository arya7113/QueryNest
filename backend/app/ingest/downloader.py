import requests
from app.services.paper_service import get_papers_to_download, mark_downloaded
import time

def download_html(arxiv_id):
    html_url = f"https://arxiv.org/html/{arxiv_id}"

    response = requests.get(html_url, timeout=30)  # Set a timeout of 30 seconds
    if response.status_code == 200:
        return response.text
    else:
        raise Exception(f"Failed to download HTML for arXiv ID {arxiv_id}. Status code: {response.status_code}")


def save_paper_file(arxiv_id, content):
    file_path = f"data/raw/{arxiv_id}.html"
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Saved HTML for {arxiv_id} to {file_path}")


if __name__ == "__main__":
    arxiv_ids = get_papers_to_download()
    for arxiv_id in arxiv_ids:
        try:
            html_content = download_html(arxiv_id)
            save_paper_file(arxiv_id, html_content)
            mark_downloaded(arxiv_id)
        except Exception as e:
            print(f"Error processing {arxiv_id}: {e}")
        time.sleep(3)  # Sleep for 3 seconds between requests to avoid overwhelming the server

