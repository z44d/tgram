import tgram
from tgram.types import ChatShareThemeBackdrops


class GetChatShareThemeBackdrops:
    async def get_chat_share_theme_backdrops(
        self: "tgram.TgBot",
    ) -> ChatShareThemeBackdrops:
        """
        Use this method to get the list of backdrops, which can be used as the background of a theme of the screen for
        sharing a link to a user or a chat. Requires no parameters.

        Telegram documentation: https://core.telegram.org/bots/api#getchatsharethemebackdrops

        :return: On success, a ChatShareThemeBackdrops object is returned.
        :rtype: :class:`tgram.types.ChatShareThemeBackdrops`
        """
        result = await self(
            "getChatShareThemeBackdrops",
        )
        return ChatShareThemeBackdrops._parse(me=self, d=result.get("result", {}))
