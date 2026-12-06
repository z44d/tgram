#🔮 Poll

**This object contains information about a poll.**

##⚙️ Properties

- **`id`** (**`str | None`** ): **Unique poll identifier**
- **`question`** (**`String`** ): **Poll question, 1-300 characters**
- **`options`** (**`PollOption'] | None`** ): **List of poll options**
- **`total_voter_count`** (**`int | None`** ): **Total number of users that voted in the poll**
- **`is_closed`** (**`bool | None`** ): **True, if the poll is closed**
- **`is_anonymous`** (**`bool | None`** ): **True, if the poll is anonymous**
- **`type`** (**`str | None`** ): **Poll type, currently can be “regular” or “quiz”**
- **`allows_multiple_answers`** (**`bool | None`** ): **True, if the poll allows multiple answers**
- **`question_entities`** (**`MessageEntity'] | None`** ): **Optional. Special entities that appear in the question. Currently, only custom emoji entities are allowed in poll questions**
- **`correct_option_ids`** (**`list['int'] | None`** ): **Optional. 0-based identifiers of the correct answer options. Available only for polls in the quiz mode, which are closed, or was sent (not forwarded) by the bot or to the private chat with the bot.**
- **`explanation`** (**`String`** ): **Optional. Text that is shown when a user chooses an incorrect answer or taps on the lamp icon in a quiz-style poll, 0-200 characters**
- **`explanation_entities`** (**`MessageEntity'] | None`** ): **Optional. Special entities like usernames, URLs, bot commands, etc. that appear in the explanation**
- **`open_period`** (**`int | None`** ): **Optional. Amount of time in seconds the poll will be active after creation**
- **`close_date`** (**`int | None`** ): **Optional. Point in time (Unix timestamp) when the poll will be automatically closed**
- **`allows_revoting`** (**`bool | None`** ): **Optional. True, if the poll allows revoting.**
- **`description`** (**`String`** ): **Optional. Poll description, 0-512 characters.**
- **`description_entities`** (**`MessageEntity'] | None`** ): **Optional. Special entities that appear in the description. Currently, only custom emoji entities are allowed in poll descriptions.**
- **`media`** (**[PollMedia](PollMedia.md)** ): **Optional. Media in the poll**
- **`explanation_media`** (**[PollMedia](PollMedia.md)** ): **Optional. Media in the quiz explanation**
- **`members_only`** (**`bool | None`** ): **Optional. True, if only members of the chat can vote in the poll**
- **`country_codes`** (**`list['str'] | None`** ): **Optional. List of country codes, for polls that are only available in certain countries**
