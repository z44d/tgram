from typing import Optional

import tgram

from .type_ import Type_


class RichBlockDocument(Type_):
    """
    This object represents a document rich block.

    Telegram Documentation: https://core.telegram.org/bots/api#richblockdocument

    :param type: Type of the rich block
    :type type: :obj:`str`

    :param document: The document
    :type document: :class:`tgram.types.Document`

    :param caption: Optional. Caption of the block
    :type caption: :class:`tgram.types.RichBlockCaption`

    :return: Instance of the class
    :rtype: :class:`tgram.types.RichBlockDocument`
    """

    def __init__(
        self,
        type: "str" = "document",
        document: "tgram.types.Document" = None,
        caption: "tgram.types.RichBlockCaption" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.type = type
        self.document = document
        self.caption = caption

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.RichBlockDocument"]:
        return (
            RichBlockDocument(
                me=me,
                json=d,
                type=d.get("type"),
                document=tgram.types.Document._parse(me=me, d=d.get("document"))
                if d.get("document")
                else None,
                caption=tgram.types.RichBlockCaption._parse(me=me, d=d.get("caption"))
                if d.get("caption")
                else None,
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
