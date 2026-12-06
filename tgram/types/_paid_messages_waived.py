from typing import Optional

import tgram

from .type_ import Type_


class PaidMessagesWaived(Type_):
    """
    Describes a service message about the sender of the message using a link of the other user, which allows sending
    messages to the user without paying Telegram Stars. Currently holds no information.

    Telegram Documentation: https://core.telegram.org/bots/api#paidmessageswaived

    :return: Instance of the class
    :rtype: :class:`tgram.types.PaidMessagesWaived`
    """

    def __init__(
        self,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.PaidMessagesWaived"]:
        # The type holds no information and is serialized as an empty object,
        # so an empty dict must be parsed as a valid instance.
        if d is None:
            return None
        if force or me is None or __class__.__name__ not in me._custom_types:
            return PaidMessagesWaived(
                me=me,
                json=d,
            )
        return Type_._custom_parse(
            __class__._parse(me=me, d=d, force=True),
            me._custom_types.get(__class__.__name__),
        )
