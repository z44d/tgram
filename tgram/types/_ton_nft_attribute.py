from typing import Optional

import tgram

from .type_ import Type_


class TonNftAttribute(Type_):
    """
    This object represents an attribute of an NFT in the TON blockchain.

    Telegram documentation: https://core.telegram.org/bots/api#tonnftattribute

    :param trait_type: Trait type of the attribute
    :type trait_type: :obj:`str`

    :param value: Value of the attribute
    :type value: :obj:`str`

    :return: Instance of the class
    :rtype: :class:`tgram.types.TonNftAttribute`
    """

    def __init__(
        self,
        trait_type: "str | None" = None,
        value: "str | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.trait_type = trait_type
        self.value = value

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.TonNftAttribute"]:
        return (
            TonNftAttribute(
                me=me,
                json=d,
                trait_type=d.get("trait_type"),
                value=d.get("value"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
