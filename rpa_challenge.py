"""
RPA Challenge — solução em Python + Playwright.

Preenche o formulário do https://rpachallenge.com/ nas rodadas do desafio.
O desafio embaralha a POSIÇÃO dos campos a cada envio; por isso localizamos
cada input pelo seu RÓTULO (label) — nunca pela posição. É a mesma disciplina
de um bom seletor de RPA: ancore no que é estável, não no que se move.

Uso:
    pip install -r requirements.txt
    playwright install chromium
    python rpa_challenge.py
"""

import io
import time

import openpyxl
import requests
from playwright.sync_api import sync_playwright

URL = "https://rpachallenge.com/"
EXCEL_URL = "https://rpachallenge.com/assets/downloadFiles/challenge.xlsx"

# Coluna do Excel -> rótulo exato exibido no formulário.
COLUMN_TO_LABEL = {
    "First Name": "First Name",
    "Last Name": "Last Name",
    "Company Name": "Company Name",
    "Role in Company": "Role in Company",
    "Address": "Address",
    "Email": "Email",
    "Phone Number": "Phone Number",
}

SUBMIT = 'input[type="submit"]'


def _cell_to_str(value) -> str:
    """Normaliza células: o telefone vem como número (evita virar '123.0')."""
    if value is None:
        return ""
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def load_records() -> list[dict]:
    """Baixa o Excel do desafio e devolve a lista de registros (um dict por linha)."""
    content = requests.get(EXCEL_URL, timeout=30).content
    workbook = openpyxl.load_workbook(io.BytesIO(content))
    sheet = workbook.active
    rows = list(sheet.iter_rows(values_only=True))

    # Cabeçalhos: .strip() por robustez; ignoramos colunas vazias (o arquivo tem uma no fim).
    headers = [str(h).strip() if h is not None else "" for h in rows[0]]
    columns = [(i, h) for i, h in enumerate(headers) if h and h.lower() != "none"]

    records = []
    for row in rows[1:]:
        if row is None or all(cell is None for cell in row):
            continue
        records.append({h: _cell_to_str(row[i]) for i, h in columns})
    return records


def solve(headless: bool = False) -> None:
    records = load_records()
    print(f"{len(records)} registros no Excel (o desafio usa só as primeiras rodadas).")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        page = browser.new_page()
        page.goto(URL)
        page.get_by_role("button", name="Start").click()

        started = time.time()
        rounds = 0
        for record in records:
            # Para quando o formulário some (o desafio terminou) — sem hardcode do nº de rodadas.
            if page.locator(SUBMIT).count() == 0:
                break
            for column, label in COLUMN_TO_LABEL.items():
                # Localiza o input pelo rótulo irmão -> robusto ao embaralhamento de posição.
                page.locator(
                    f'xpath=//label[normalize-space(.)="{label}"]/following-sibling::input'
                ).fill(record.get(column, ""))
            page.locator(SUBMIT).click()
            rounds += 1
            print(f"Rodada {rounds} enviada.")

        elapsed = time.time() - started

        page.wait_for_timeout(1500)
        try:
            message = page.get_by_text("Congratulations", exact=False).first.inner_text(timeout=5000)
            print("\n" + message.strip())
        except Exception:
            print("\nDesafio concluído — confira a taxa de sucesso na tela.")

        print(f"{rounds} rodadas em {elapsed:.2f}s.")
        page.wait_for_timeout(3000)
        browser.close()


if __name__ == "__main__":
    solve()
