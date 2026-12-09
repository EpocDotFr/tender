# Sending requests

Use [tender.request][] (all examples assume you already have an asyncio context):

```python
import tender

context = ...

response = await tender.request('gemini://geminiprotocol.net/', context)
```

A [tender.Response][] instance will be returned.

## Custom timeout

There's a 5-second timeout by default for the whole request process. You can change that with the third `timeout` argument:

```python
import tender

context = ...

response = await tender.request('gemini://geminiprotocol.net/', context, timeout=10) # 10 seconds
```
