from typing import Optional

import tgram

from .type_ import Type_


class WidgetQueryWallet(Type_):
    """
    This object describes a TON wallet of the user, which is used in a query from a widget.

    Telegram Documentation: https://core.telegram.org/bots/api#widgetquerywallet

    :param address: Address of the wallet
    :type address: :obj:`str`

    :param amount: Balance of the wallet, in the smallest units of the cryptocurrency, as a decimal number
    :type amount: :obj:`str`

    :param public_key: Optional. Hex-encoded public key of the wallet; omitted if unknown
    :type public_key: :obj:`str`

    :param state_init: Optional. Base64-encoded serialized StateInit of the wallet contract;
        omitted if and only if public_key is omitted
    :type state_init: :obj:`str`

    :return: Instance of the class
    :rtype: :class:`tgram.types.WidgetQueryWallet`
    """

    def __init__(
        self,
        address: "str | None" = None,
        amount: "str | None" = None,
        public_key: "str | None" = None,
        state_init: "str | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.address = address
        self.amount = amount
        self.public_key = public_key
        self.state_init = state_init

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.WidgetQueryWallet"]:
        return (
            WidgetQueryWallet(
                me=me,
                json=d,
                address=d.get("address"),
                amount=d.get("amount"),
                public_key=d.get("public_key"),
                state_init=d.get("state_init"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
