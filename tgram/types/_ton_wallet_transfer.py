from typing import Optional

import tgram

from .type_ import Type_


class TonWalletTransfer(Type_):
    """
    Describes a service message about a transfer with a TON wallet.

    Telegram documentation: https://core.telegram.org/bots/api#tonwallettransfer

    :param transaction_id: Unique identifier of the transaction; may be empty if the transfer hasn't been sent yet
    :type transaction_id: :obj:`str`

    :param peer_address: Address of the transfer peer in the TON blockchain
    :type peer_address: :obj:`str`

    :param amount: The amount of transferred cryptocurrency, in the smallest units of the cryptocurrency, as a decimal
        number; negative for outgoing transfers
    :type amount: :obj:`str`

    :param comment: Optional. Comment added to the transfer; omitted if the comment is encrypted
    :type comment: :obj:`str`

    :return: Instance of the class
    :rtype: :class:`tgram.types.TonWalletTransfer`
    """

    def __init__(
        self,
        transaction_id: "str | None" = None,
        peer_address: "str | None" = None,
        amount: "str | None" = None,
        comment: "str | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.transaction_id = transaction_id
        self.peer_address = peer_address
        self.amount = amount
        self.comment = comment

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.TonWalletTransfer"]:
        return (
            TonWalletTransfer(
                me=me,
                json=d,
                transaction_id=d.get("transaction_id"),
                peer_address=d.get("peer_address"),
                amount=d.get("amount"),
                comment=d.get("comment"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
