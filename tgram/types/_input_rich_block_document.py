from typing import Optional

import tgram

from .type_ import Type_


class InputRichBlockDocument(Type_):
    def __init__(
        self,
        type: "str" = "document",
        document: "tgram.types.InputMediaDocument" = None,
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
    ) -> Optional["tgram.types.InputRichBlockDocument"]:
        return (
            InputRichBlockDocument(
                me=me,
                json=d,
                type=d.get("type"),
                document=tgram.types.InputMediaDocument._parse(
                    me=me, d=d.get("document")
                )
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
