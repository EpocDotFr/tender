# Sending requests

Use [tender.request][] (all examples assume you already have an asyncio context):

```python
import tender

context = ...

try:
    response = await tender.request('gemini://geminiprotocol.net/', context)
except ValueError:
    # On invalid URL or malformed response
    ...
except OSError:
    # All other errors
    ...
```

A [tender.Response][] instance will be returned.

## Custom timeout

There's a 5-second timeout by default for the whole request process. You can change that with the third `timeout` argument:

```python
import tender

context = ...

try:
    response = await tender.request('gemini://geminiprotocol.net/', context, timeout=10) # 10 seconds
except TimeoutError: # Note it's an OSError subclass
    # Timeout reached
    ...
except ValueError:
    # On invalid URL or malformed response
    ...
except OSError:
    # All other errors
    ...
```
