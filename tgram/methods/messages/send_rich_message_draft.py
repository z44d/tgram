import tgram
from tgram.types import InputRichMessage


class SendRichMessageDraft:
    async def send_rich_message_draft(
        self: "tgram.TgBot",
        chat_id: int,
        draft_id: int,
        rich_message: InputRichMessage,
        message_thread_id: int | None = None,
        can_stop: bool | None = None,
        keep_on_stop: bool | None = None,
    ) -> bool:
        """
        Use this method to stream a partial rich message to a user while the message is being generated.
        Note that the streamed draft is ephemeral and acts as a temporary 30-second preview - once the output
        is finalized, you must call sendRichMessage with the complete message to persist it in the user's chat.
        Returns True on success.

        Telegram documentation: https://core.telegram.org/bots/api#sendrichmessagedraft

        :param chat_id: Unique identifier for the target private chat
        :type chat_id: :obj:`int`

        :param draft_id: Unique identifier of the message draft; must be non-zero. Changes to drafts with the
            same identifier are animated. Otherwise, the draft is replaced without animation.
        :type draft_id: :obj:`int`

        :param rich_message: The partial message to be streamed. Direct upload of new files and explicit
            upload of files by a URL aren't supported.
        :type rich_message: :class:`tgram.types.InputRichMessage`

        :param message_thread_id: Unique identifier for the target message thread
        :type message_thread_id: :obj:`int`

        :param can_stop: Pass True to show the user a button to stop further drafts. The bot will receive an
            Update "stopped_message_generation" if the user presses the button.
        :type can_stop: :obj:`bool`

        :param keep_on_stop: Pass True to keep the draft in the chat when the button is pressed. The draft will
            still disappear after a short time or if the bot sends a message. To fully preserve the partial draft,
            the bot should send it as a new message.
        :type keep_on_stop: :obj:`bool`

        :return: Returns True on success.
        :rtype: :obj:`bool`
        """
        result = await self(
            "sendRichMessageDraft",
            chat_id=chat_id,
            message_thread_id=message_thread_id,
            draft_id=draft_id,
            rich_message=rich_message,
            can_stop=can_stop,
            keep_on_stop=keep_on_stop,
        )
        return result.get("result", {})
