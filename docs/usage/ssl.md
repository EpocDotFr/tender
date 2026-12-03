# Setting up the SSL context

The Gemini protocol *requires* usage of TLS >= 1.2. The first thing you thus have to do is to set up an SSL context.

A bare-minimum, Gemini-compliant context can be created and used right away:

```python
import tender

context = tender.create_default_ssl_context()
```

This method creates a preconfigured [ssl.SSLContext](https://docs.python.org/3.14/library/ssl.html#ssl.SSLContext)
instance. This context will *not* validate any certificate and will accept *any* certificate since most Gemini
servers use self-signed certificates.

## Using a client certificate

Create a default SSL context, and set your certificates using Python's
[load_cert_chain()](https://docs.python.org/3.14/library/ssl.html#ssl.SSLContext.load_cert_chain):

```python
import tender

context = tender.create_default_ssl_context()
context.load_cert_chain('cert.pem', 'key.pem')
```

Note that you must of course use one context per identity.
