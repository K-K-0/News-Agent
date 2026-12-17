import os



def save_newsletter(
        markdown_content,
        html_content
):


    os.makedirs(
        "output",
        exist_ok=True
    )


    with open(
        "output/newsletter.md",
        "w",
        encoding="utf-8"
    ) as f:

        f.write(markdown_content)



    with open(
        "output/newsletter.html",
        "w",
        encoding="utf-8"
    ) as f:

        f.write(html_content)



    return {

        "markdown":
        "output/newsletter.md",

        "html":
        "output/newsletter.html"

    }