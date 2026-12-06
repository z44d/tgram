from typing import Optional

import tgram

from .type_ import Type_


class RichTextTonAddress(Type_):
    """
    This object represents an address in the TON blockchain rich text.

    Telegram Documentation: https://core.telegram.org/bots/api#richtexttonaddress

    :param type: Type of the rich text
    :type type: :obj:`str`

    :param text: Text of the address
    :type text: :obj:`str`

    :param address: The address
    :type address: :obj:`str`

    :return: Instance of the class
    :rtype: :class:`tgram.types.RichTextTonAddress`
    """

    def __init__(
        self,
        type: "str" = "ton_address",
        text: "str | None" = None,
        address: "str | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.type = type
        self.text = text
        self.address = address

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.RichTextTonAddress"]:
        return (
            RichTextTonAddress(
                me=me,
                json=d,
                type=d.get("type"),
                text=d.get("text"),
                address=d.get("address"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
