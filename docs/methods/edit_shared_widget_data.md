#🔧 edit_shared_widget_data

**Use this method to edit public data of a shared widget created by the bot. A shared widget can be edited**

##⚙️ Parameters

- **`widget_id`** (**`str`** ): **Unique identifier of the shared widget**
- **`public_data`** (**`str`** ): **New public data of the widget, 0-1024 bytes; pass an empty string to remove the public data**
- **`cache_time`** (**`int | None`** ) (`optional`): **The maximum amount of time in seconds that the public data of the widget may be cached
client-side; 5-3600. If omitted, then the current value is kept, which is 30 by default.**

##📲 Returns

#### `bool`

##📀 Examples

-🪫 **Required Parameters**

```python
await bot.edit_shared_widget_data(
    widget_id=your_widget_id_here,
    public_data=your_public_data_here
)
```

-🔋 **All Parameters**

```python
await bot.edit_shared_widget_data(
    widget_id=your_widget_id_here,
    public_data=your_public_data_here,
    cache_time=your_cache_time_here
)
```
