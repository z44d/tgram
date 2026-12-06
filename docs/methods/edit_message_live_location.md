#🔧 edit_message_live_location

**Use this method to edit live location messages.**

##⚙️ Parameters

- **`latitude`** (**`float`** )
- **`longitude`** (**`float`** )
- **`business_connection_id`** (**`str | None`** ) (`optional`)
- **`chat_id`** (**`int | str | None`** ) (`optional`)
- **`message_id`** (**`int | None`** ) (`optional`)
- **`inline_message_id`** (**`str | None`** ) (`optional`)
- **`live_period`** (**`int | None`** ) (`optional`)
- **`horizontal_accuracy`** (**`float | None`** ) (`optional`)
- **`heading`** (**`int | None`** ) (`optional`)
- **`proximity_alert_radius`** (**`int | None`** ) (`optional`)
- **`reply_markup`** (**[InlineKeyboardMarkup](../types/InlineKeyboardMarkup.md)** ) (`optional`)

##📲 Returns

#### `Message | bool`

##📀 Examples

-🪫 **Required Parameters**

```python
await bot.edit_message_live_location(
    latitude=your_latitude_here,
    longitude=your_longitude_here
)
```

-🔋 **All Parameters**

```python
await bot.edit_message_live_location(
    latitude=your_latitude_here,
    longitude=your_longitude_here,
    business_connection_id=your_business_connection_id_here,
    chat_id=your_chat_id_here,
    message_id=your_message_id_here,
    inline_message_id=your_inline_message_id_here,
    live_period=your_live_period_here,
    horizontal_accuracy=your_horizontal_accuracy_here,
    heading=your_heading_here,
    proximity_alert_radius=your_proximity_alert_radius_here,
    reply_markup=your_reply_markup_here
)
```
