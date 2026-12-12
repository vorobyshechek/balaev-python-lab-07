from html import escape


def make_tag(tag):
    """Создать функцию для экранирования текста и вставки в тег."""
    if not isinstance(tag, str) or tag not in ("p", "h1", "div"):
        return None

    def wrap(text):
        if not isinstance(text, str):
            return None
        return f"<{tag}>{escape(text)}</{tag}>"

    return wrap


def main():
    paragraph = make_tag("p")
    title = make_tag("h1")
    if paragraph is not None and title is not None:
        print(paragraph("x < y"))
        print(title("A & B"))
        print(paragraph(""))
        print(title(42))
    print(make_tag("a"))
    print(make_tag(None))


if __name__ == "__main__":
    main()

