from typing import Optional

import tgram

from .type_ import Type_


class MessageGenerationStopped(Type_):
    """
    This object describes an update about a user stopping message generation.

    Telegram Documentation: https://core.telegram.org/bots/api#messagegenerationstopped

    :param chat: Chat in which the message is generated
    :type chat: :class:`tgram.types.Chat`

    :param message_thread_id: Optional. Unique identifier of the message thread in which the message is generated
    :type message_thread_id: :obj:`int`

    :param draft_id: Unique identifier of the message draft which was stopped
    :type draft_id: :obj:`int`

    :return: Instance of the class
    :rtype: :class:`tgram.types.MessageGenerationStopped`
    """

    def __init__(
        self,
        chat: "tgram.types.Chat" = None,
        message_thread_id: "int | None" = None,
        draft_id: "int | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.chat = chat
        self.message_thread_id = message_thread_id
        self.draft_id = draft_id

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.MessageGenerationStopped"]:
        return (
            MessageGenerationStopped(
                me=me,
                json=d,
                chat=tgram.types.Chat._parse(me=me, d=d.get("chat")),
                message_thread_id=d.get("message_thread_id"),
                draft_id=d.get("draft_id"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
