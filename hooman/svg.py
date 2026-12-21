from xml.sax.saxutils import escape, quoteattr


class SVG:
    @classmethod
    def tag(
        cls, tag_name: str, content: str = "", attributes: dict = None, self_close=False
    ) -> str:
        if attributes is None:
            attributes = {}
        attribs = []
        for k in attributes:
            if attributes[k] is not None:
                attribs.append(f"{k}={quoteattr(str(attributes[k]))}")

        attribs_str = " ".join(attribs)

        if not self_close:
            return f"<{tag_name} {attribs_str}>{escape(content)}</{tag_name}>"
        else:
            return f"<{tag_name} {attribs_str}/>"

    @classmethod
    def save(cls, commands, path, width, height):
        if len(commands) == 0:
            print("warning! SVG mode not enabled!")
            return
        commands_str = "\n".join(commands)
        string = f"""
<svg version="1.1"
     width="{width}" height="{height}"
     xmlns="http://www.w3.org/2000/svg">

{commands_str}

</svg>
"""

        with open(path, "w+") as f:
            f.write(string)

        print("saved svg to", path)
