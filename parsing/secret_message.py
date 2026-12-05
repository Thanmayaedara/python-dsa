import requests
from bs4 import BeautifulSoup


def print_secret_message(doc_url: str) -> None:
    """
    Fetches a published online document containing a table of
    (x-coordinate, character, y-coordinate) triples, and prints
    the grid of characters they describe. When printed in a
    fixed-width font, the grid forms a graphic of uppercase
    letters (the secret message).

    :param doc_url: URL of the published online document.
    """
    points = _fetch_points(doc_url)
    grid = _build_grid(points)
    _print_grid(grid)


def _fetch_points(doc_url: str):
    """Downloads the doc and extracts (x, char, y) triples from its table."""
    response = requests.get(doc_url, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table")
    if table is None:
        raise ValueError("No table found in the document.")

    points = []
    rows = table.find_all("tr")
    # Skip the header row.
    for row in rows[1:]:
        cells = row.find_all(["td", "th"])
        if len(cells) < 3:
            continue
        x_text = cells[0].get_text().strip()
        char_text = cells[1].get_text()
        y_text = cells[2].get_text().strip()

        if not x_text or not y_text:
            continue

        x = int(x_text)
        y = int(y_text)
        # The character cell may contain the char plus whitespace/newlines;
        # take the first non-whitespace character (falls back to a space
        # if the cell is somehow blank).
        stripped = char_text.strip()
        char = stripped[0] if stripped else " "

        points.append((x, char, y))

    return points


def _build_grid(points):
    """Builds a 2D list of characters from the parsed points."""
    if not points:
        return [[]]

    max_x = max(p[0] for p in points)
    max_y = max(p[2] for p in points)

    grid = [[" "] * (max_x + 1) for _ in range(max_y + 1)]
    for x, char, y in points:
        grid[y][x] = char

    return grid


def _print_grid(grid) -> None:
    # y=0 is the bottom row in this coordinate system (y increases upward),
    # so print rows from the highest y down to 0.
    for row in reversed(grid):
        print("".join(row))


if __name__ == "__main__":
    example_url = (

"https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"
 )
    print_secret_message(example_url)
