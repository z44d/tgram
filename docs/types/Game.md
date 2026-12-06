#🔮 Game

**This object represents a game. Use BotFather to create and edit games, their short names will act as unique identifiers.**

##⚙️ Properties

- **`title`** (**`str | None`** ): **Title of the game**
- **`description`** (**`str | None`** ): **Description of the game**
- **`photo`** (**`PhotoSize'] | None`** ): **Photo that will be displayed in the game message in chats.**
- **`text`** (**`str | None`** ): **Optional. Brief description of the game or high scores included in the game message. Can be
automatically edited to include current high scores for the game when the bot calls setGameScore, or manually edited
using editMessageText. 0-4096 characters.**
- **`text_entities`** (**`MessageEntity'] | None`** ): **Optional. Special entities that appear in text, such as usernames, URLs, bot commands, etc.**
- **`animation`** (**[Animation](Animation.md)** ): **Optional. Animation that will be displayed in the game message in chats. Upload via BotFather**
