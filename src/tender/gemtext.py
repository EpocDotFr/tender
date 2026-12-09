from typing import NamedTuple, Optional, List, Union
import re

link_regex = re.compile(r'=>\s*(?P<url>\S+)(?:\s+(?P<label>.+))?')


class Text(NamedTuple):
    """A line of text."""

    text: str
    """The text. An empty string denotes just a line break."""


class Link(NamedTuple):
    """A link."""

    url: str
    """The target URL."""

    label: Optional[str]
    """The optional label for the link."""


class Heading1(NamedTuple):
    """A level 1 subtitle."""

    text: str
    """The subtitle text."""


class Heading2(NamedTuple):
    """A level 2 subtitle."""

    text: str
    """The subtitle text."""


class Heading3(NamedTuple):
    """A level 3 subtitle."""

    text: str
    """The subtitle text."""


class ListItem(NamedTuple):
    """A list item."""

    text: str
    """The text of the list item."""


class Quote(NamedTuple):
    """A quote."""

    text: str
    """The content of the quote."""


class Preformatted(NamedTuple):
    """A preformatted text."""

    text: str
    """The preformatted text."""

    alt: Optional[str]
    """The optional "alt" text."""


class Gemtext:
    """A parsed Gemtext document.

    !!! warning

        This class is not meant to be instantiated manually.
    """

    def __init__(self, lang: Optional[Union[str, List[str]]] = None):
        self.lines: List[Union[Text, Link, Heading1, Heading2, Heading3, ListItem, Quote, Preformatted]] = []
        """A list of parsed lines constituting the Gemtext document."""

        self.lang: Optional[List[str]] = lang if isinstance(lang, list) else lang.split(',') if isinstance(lang, str) else None
        """A list of language codes or `None` if there's none."""

    def text(self, text: str) -> None:
        self.lines.append(
            Text(text)
        )

    def link(self, url: str, label: Optional[str] = None) -> None:
        self.lines.append(
            Link(url, label)
        )

    def heading_1(self, text: str) -> None:
        self.lines.append(
            Heading1(text)
        )

    def heading_2(self, text: str) -> None:
        self.lines.append(
            Heading2(text)
        )

    def heading_3(self, text: str) -> None:
        self.lines.append(
            Heading3(text)
        )

    def list_item(self, text: str) -> None:
        self.lines.append(
            ListItem(text)
        )

    def quote(self, text: str) -> None:
        self.lines.append(
            Quote(text)
        )

    def preformatted(self, text: str, alt: Optional[str] = None) -> None:
        self.lines.append(
            Preformatted(text, alt)
        )

    @staticmethod
    def create(body: str, lang: Optional[Union[str, List[str]]] = None) -> Gemtext:
        gemtext = Gemtext(lang)

        pre = False
        pre_text = ''
        pre_alt = None

        for line in body.splitlines():
            if line.startswith('```'):
                if not pre:
                    pre = True

                    pre_text = ''
                    pre_alt = line.removeprefix('```').lstrip() or None
                else:
                    pre = False

                    gemtext.preformatted(pre_text, pre_alt)
            elif pre:
                pre_text += f'{line}\r\n'
            elif line.startswith('=>'):
                match = link_regex.fullmatch(line)

                if match:
                    match = match.groupdict()

                    gemtext.link(match.get('url'), match.get('label')) # type: ignore[assignment]
                else:
                    gemtext.text(line)
            elif line.startswith('###'):
                gemtext.heading_3(
                    line.removeprefix('###').lstrip()
                )
            elif line.startswith('##'):
                gemtext.heading_2(
                    line.removeprefix('##').lstrip()
                )
            elif line.startswith('#'):
                gemtext.heading_1(
                    line.removeprefix('#').lstrip()
                )
            elif line.startswith('* '):
                gemtext.list_item(
                    line.removeprefix('*').lstrip()
                )
            elif line.startswith('>'):
                gemtext.quote(
                    line.removeprefix('>').lstrip()
                )
            else:
                gemtext.text(line)

        if pre:
            gemtext.preformatted(pre_text, pre_alt)

        return gemtext
