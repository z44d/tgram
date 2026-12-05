from typing import Optional

import tgram

from .type_ import Type_


class WidgetQueryTypeSentTransaction(Type_):
    """
    The query notifies the bot about a transaction sent from a TON wallet of the user who sent the query.

    Telegram Documentation: https://core.telegram.org/bots/api#widgetquerytypesenttransaction

    :param type: Type of the query, always “sent_transaction”
    :type type: :obj:`str`

    :param wallet: The wallet from which the transaction was sent
    :type wallet: :class:`tgram.types.WidgetQueryWallet`

    :param msg_hash: Value of msg_hash of the transaction
    :type msg_hash: :obj:`str`

    :return: Instance of the class
    :rtype: :class:`tgram.types.WidgetQueryTypeSentTransaction`
    """

    def __init__(
        self,
        type: "str | None" = None,
        wallet: "tgram.types.WidgetQueryWallet" = None,
        msg_hash: "str | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.type = type
        self.wallet = wallet
        self.msg_hash = msg_hash

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.WidgetQueryTypeSentTransaction"]:
        return (
            WidgetQueryTypeSentTransaction(
                me=me,
                json=d,
                type=d.get("type"),
                wallet=tgram.types.WidgetQueryWallet._parse(me=me, d=d.get("wallet")),
                msg_hash=d.get("msg_hash"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
