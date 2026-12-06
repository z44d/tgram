#🔧 answer_widget_query

**Use this method to send an answer to a query from a widget. The query must be answered within 15 seconds.**

##⚙️ Parameters

- **`widget_query_id`** (**`str`** ): **Unique identifier for the query to be answered**
- **`data`** (**`str | None`** ) (`optional`): **Data to be returned to the widget, 0-1024 bytes**

##📲 Returns

#### `bool`

##📀 Examples

-🪫 **Required Parameters**

```python
await bot.answer_widget_query(
    widget_query_id=your_widget_query_id_here
)
```

-🔋 **All Parameters**

```python
await bot.answer_widget_query(
    widget_query_id=your_widget_query_id_here,
    data=your_data_here
)
```
