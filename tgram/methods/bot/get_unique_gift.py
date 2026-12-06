import tgram
from tgram.types import UniqueGift


class GetUniqueGift:
    async def get_unique_gift(self: "tgram.TgBot", name: str) -> UniqueGift:
        """
        Use this method to get information about a unique gift by its name. Returns a UniqueGift object on success.

        Telegram documentation: https://core.telegram.org/bots/api#getuniquegift

        :param name: Unique name of the gift
        :type name: :obj:`str`

        :return: On success, a UniqueGift object is returned.
        :rtype: :class:`tgram.types.UniqueGift`
        """
        result = await self(
            "getUniqueGift",
            name=name,
        )
        return UniqueGift._parse(me=self, d=result.get("result", {}))
