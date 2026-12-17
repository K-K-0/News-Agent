import markdown



def generate_html(markdown_content):

    html_body = markdown.markdown(
        markdown_content,
        extensions=[
            "fenced_code"
        ]
    )


    html_template = f"""

        <!DOCTYPE html>
        <html>
        <head>
        <title>
            Weekly AI Agent Newsletter
        </title>

        <style>

        body {{
            font-family: Arial, sans-serif;
            max-width: 900px;
            margin: auto;
            padding: 30px;
            line-height: 1.6;
        }}

        h1 {{ text-align:center; }}

        h2 {{ margin-top:30px; }}

        .card {{
            padding:20px;
            margin:20px 0;
            border-radius:10px;
            background:#f5f5f5;
        }}

        </style>
        </head>
        <body>
        <div class="card">

        {html_body}

        </div>
        </body>
        </html>

    """

    return html_template