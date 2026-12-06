import tgram
from tgram.types import BotFullInfo


class GetMe:
    async def get_me(self: "tgram.TgBot") -> BotFullInfo:
        """
        Returns basic information about the bot in form of a BotFullInfo object.

        Telegram documentation: https://core.telegram.org/bots/api#getme
        """

        result = await self(
            "getMe",
        )
        return BotFullInfo._parse(me=self, d=result.get("result", {}))
