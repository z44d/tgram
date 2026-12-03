from typing import Optional

import tgram

from .type_ import Type_


class EphemeralMessageParameters(Type_):
    """
    Describes the parameters of an ephemeral message to be sent.

    Telegram documentation: https://core.telegram.org/bots/api#ephemeralmessageparameters

    :param receiver_user_id: Optional. Identifier of the user who will receive the message; required unless the message is sent as an ephemeral reply to a callback query. If omitted, then the parameter chat_id of the method is ignored. If specified together with callback_query_id, then it must be the identifier of the user who pressed the button. Must be omitted for messages sent in chats where the bot isn't a member, unless the message is a reply to an ephemeral message. It is not guaranteed that the user will receive the message, especially if they are offline. See here for more details.
    :type receiver_user_id: :obj:`int`

    :param callback_query_id: Optional. Identifier of the callback query which triggered the message, if any. If specified and receiver_user_id is omitted, then the message is sent as an ephemeral reply to the callback query and will be shown only to the user who pressed the button. Ephemeral replies can't be sent to callback queries from messages in channel direct messages chats. The bot must still answer the callback query using answerCallbackQuery.
    :type callback_query_id: :obj:`str`

    :param replace_callback_query_message: Optional. Pass True if the ephemeral message must be shown in place of the original message. Must be False for callback queries from ephemeral messages, which must be edited using regular editEphemeralMessage… methods.
    :type replace_callback_query_message: :obj:`bool`

    :return: Instance of the class
    :rtype: :class:`tgram.types.EphemeralMessageParameters`
    """

    def __init__(
        self,
        receiver_user_id: "int | None" = None,
        callback_query_id: "str | None" = None,
        replace_callback_query_message: "bool | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.receiver_user_id = receiver_user_id
        self.callback_query_id = callback_query_id
        self.replace_callback_query_message = replace_callback_query_message

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.EphemeralMessageParameters"]:
        return (
            EphemeralMessageParameters(
                me=me,
                json=d,
                receiver_user_id=d.get("receiver_user_id"),
                callback_query_id=d.get("callback_query_id"),
                replace_callback_query_message=d.get("replace_callback_query_message"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
