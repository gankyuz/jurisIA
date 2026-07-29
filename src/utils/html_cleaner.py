from bs4 import BeautifulSoup


class HTMLCleaner:
    @staticmethod
    def clean(html: str) -> str:
        return BeautifulSoup(
            html,
            "html.parser",
        ).get_text(separator="\n", strip=True)
