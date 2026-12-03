import tgram


class DeleteEphemeralMessage:
    async def delete_ephemeral_message(
        self: "tgram.TgBot",
        chat_id: int | str,
        receiver_user_id: int,
        ephemeral_message_id: int,
    ) -> bool:
        """
        Use this method to delete an ephemeral message. Note that it is not guaranteed that the user will receive
        the message deletion event, especially if they are offline. Returns True on success.

        Telegram documentation: https://core.telegram.org/bots/api#deleteephemeralmessage

        :param chat_id: Unique identifier for the target chat or username of the target supergroup in the format @username
        :type chat_id: :obj:`int` or :obj:`str`

        :param receiver_user_id: Identifier of the user who received the message
        :type receiver_user_id: :obj:`int`

        :param ephemeral_message_id: Identifier of the ephemeral message to delete
        :type ephemeral_message_id: :obj:`int`

        :return: On success, True is returned.
        :rtype: :obj:`bool`
        """
        result = await self(
            "deleteEphemeralMessage",
            chat_id=chat_id,
            receiver_user_id=receiver_user_id,
            ephemeral_message_id=ephemeral_message_id,
        )
        return result.get("result", {})
