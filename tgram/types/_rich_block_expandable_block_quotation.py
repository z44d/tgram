from typing import Optional

import tgram

from .type_ import Type_


class RichBlockExpandableBlockQuotation(Type_):
    """
    This object represents an expandable block quotation rich block.

    Telegram Documentation: https://core.telegram.org/bots/api#richblockexpandableblockquotation

    :param type: Type of the rich block
    :type type: :obj:`str`

    :param blocks: Content of the block
    :type blocks: :obj:`list` of :class:`tgram.types.RichBlock`

    :param credit: Optional. Credit of the block
    :type credit: :class:`tgram.types.RichText`

    :return: Instance of the class
    :rtype: :class:`tgram.types.RichBlockExpandableBlockQuotation`
    """

    def __init__(
        self,
        type: "str" = "expandable_blockquote",
        blocks: list["tgram.types.RichBlock"] | None = None,
        credit: "tgram.types.RichText" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.type = type
        self.blocks = blocks
        self.credit = credit

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.RichBlockExpandableBlockQuotation"]:
        return (
            RichBlockExpandableBlockQuotation(
                me=me,
                json=d,
                type=d.get("type"),
                blocks=[tgram.utils.rich_block_parse(me, i) for i in d.get("blocks")]
                if d.get("blocks")
                else None,
                credit=tgram.utils.rich_text_parse(me, d.get("credit"))
                if d.get("credit")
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
