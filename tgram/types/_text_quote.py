from typing import Optional

import tgram
from tgram.utils import String, rich_text_parse

from .type_ import Type_


class TextQuote(Type_):
    """
    This object contains information about the quoted part of a message that is replied to by the given message.

    Telegram documentation: https://core.telegram.org/bots/api#textquote

    :param text: Text of the quoted part of a message that is replied to by the given message; may be empty if the quote was chosen from a rich message
    :type text: :class:`tgram.utils.String`

    :param entities: Optional. Special entities that appear in the quote. Currently, only bold, italic, underline, strikethrough, spoiler, custom_emoji, and date_time entities are kept in quotes.
    :type entities: :obj:`list` of :class:`MessageEntity`

    :param rich_texts: Optional. Rich text of the quote if it was chosen from a rich message. May contain only plain text, RichTextBold, RichTextItalic, RichTextUnderline, RichTextStrikethrough, RichTextSpoiler, RichTextSubscript, RichTextSuperscript, RichTextDateTime, RichTextCustomEmoji, RichTextMathematicalExpression, and arrays of them.
    :type rich_texts: :obj:`list` of :class:`tgram.types.RichText`

    :param position: Approximate quote position in the original message in UTF-16 code units as specified by the sender. For quotes from rich messages, it is the position in the text formed by joining plain texts of all quotable texts of the message, separated by line feeds.
    :type position: :obj:`int`

    :param is_manual: Optional. True, if the quote was chosen manually by the message sender. Otherwise, the quote was added automatically by the server.
    :type is_manual: :obj:`bool`

    :return: Instance of the class
    :rtype: :class:`TextQuote`
    """

    def __init__(
        self,
        text: "String" = None,
        position: "int | None" = None,
        entities: list["tgram.types.MessageEntity"] | None = None,
        rich_texts: list["tgram.types.RichText"] | None = None,
        is_manual: "bool | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.text = String(text).put(entities)
        self.entities = entities
        self.rich_texts = rich_texts
        self.position = position
        self.is_manual = is_manual

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.TextQuote"]:
        return (
            TextQuote(
                me=me,
                json=d,
                text=d.get("text"),
                position=d.get("position"),
                entities=[
                    tgram.types.MessageEntity._parse(me=me, d=i)
                    for i in d.get("entities")
                ]
                if d.get("entities")
                else None,
                rich_texts=[rich_text_parse(me=me, d=i) for i in d.get("rich_texts")]
                if d.get("rich_texts")
                else None,
                is_manual=d.get("is_manual"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
